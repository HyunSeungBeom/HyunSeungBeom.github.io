"""요약 모델 고르기와 호출

모델 이름을 코드에 하나만 박아 두면 제공자가 그 모델을 은퇴시키는 날 글이 멈춘다
(2026-08-16 Groq의 llama-3.3-70b-versatile). 그래서 실행할 때마다 제공자의 모델 목록을 읽어
지금 쓸 수 있는 모델을 고르고, 실패하면 다음 후보로 넘어간다.
"""

import json
import os
import re
import time

from . import config, net

GROQ_BASE = "https://api.groq.com/openai/v1"
GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta/openai"

NOT_CHAT = re.compile(r"whisper|guard|tts|orpheus|embed|compound|playai|image|audio|live|safeguard", re.I)
FOREIGN_SCRIPT = re.compile(
    "[぀-ヿ㐀-䶿一-鿿Ѐ-ӿ؀-ۿऀ-ॿ฀-๿]"
)
HANGUL = re.compile("[가-힣]")
URL = re.compile(r"https?://\S+|www\.\S+")

RETRY_HINT = "형식이 맞지 않았습니다. 한글로만(한자·일본어 없이), 요청한 키만 있는 JSON 하나로 다시 답하세요."


def is_korean(text):
    """한글이 들어 있고 한자·가나 같은 다른 문자가 섞이지 않았는지."""
    return bool(HANGUL.search(text)) and not FOREIGN_SCRIPT.search(text)


def clean(text):
    """모델이 쓴 문장에서 URL과 강조 기호를 빼고 한 줄로 만든다."""
    text = URL.sub("", text)
    text = re.sub(r"[*`]|__", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_json(text):
    """답에서 첫 { 부터 마지막 } 까지를 JSON으로 읽는다. 못 읽으면 None."""
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        return json.loads(text[start:end + 1])
    except ValueError:
        return None


def pick_groq_models(available):
    """선호 순서대로 고르고, 다 은퇴했으면 목록의 다른 채팅 모델을 쓴다."""
    ordered = [m for m in config.GROQ_MODELS if m in available]
    ordered += sorted(m for m in available if m not in ordered and not NOT_CHAT.search(m))
    return ordered[:3]


def pick_gemini_models(available):
    """버전이 높은 Flash 계열부터. lite와 preview는 뒤로 미룬다."""
    ids = [m.split("/", 1)[-1] for m in available]
    flash = [m for m in ids if "gemini" in m and "flash" in m and not NOT_CHAT.search(m)]

    def rank(model):
        version = re.search(r"\d+(?:\.\d+)?", model)
        return (float(version.group()) if version else 0.0, "lite" not in model, "preview" not in model)

    return sorted(flash, key=rank, reverse=True)[:2]


def list_models(base, key):
    res = net.get(f"{base}/models", headers={"Authorization": f"Bearer {key}"}, retries=1)
    res.raise_for_status()
    return [m["id"] for m in res.json().get("data", [])]


def chat_http(base, key, model, messages):
    """OpenAI 호환 채팅 API 한 번. 한도(429)는 기다렸다 다시, JSON 모드를 못 쓰면 빼고 다시."""
    body = {"model": model, "messages": messages, "temperature": 0.4,
            "response_format": {"type": "json_object"}}
    if model.startswith("openai/gpt-oss"):
        body["reasoning_effort"] = "low"  # 생각 단계 토큰을 줄여 무료 한도(분당 토큰)에 덜 걸리게 한다
    for _ in range(3):
        res = net.post(f"{base}/chat/completions", json=body, headers={"Authorization": f"Bearer {key}"})
        if res.status_code == 429:
            try:
                wait = float(res.headers.get("retry-after") or 20)
            except ValueError:
                wait = 20
            time.sleep(min(wait, 60))
            continue
        if res.status_code == 400 and "response_format" in body and "response_format" in res.text:
            body.pop("response_format")
            continue
        res.raise_for_status()
        return res.json()["choices"][0]["message"].get("content") or ""
    raise RuntimeError("요청 한도에 계속 걸렸습니다")


class Writer:
    """(제공자, 모델) 후보를 순서대로 써 보는 요약기. 후보가 없으면 늘 None을 돌려준다."""

    def __init__(self, candidates, chat=chat_http):
        self.candidates = list(candidates)  # [(제공자, base, key, 모델)]
        self.chat = chat
        self.used = []

    @classmethod
    def from_env(cls):
        candidates = []
        sources = [("Groq", GROQ_BASE, "GROQ_API_KEY", pick_groq_models),
                   ("Gemini", GEMINI_BASE, "GEMINI_API_KEY", pick_gemini_models)]
        for provider, base, env, pick in sources:
            key = os.environ.get(env)
            if not key:
                continue
            try:
                candidates += [(provider, base, key, m) for m in pick(list_models(base, key))]
            except Exception as e:
                print(f"[경고] {provider} 모델 목록을 읽지 못했습니다: {e}")
        print("요약 모델 후보: " + (", ".join(f"{m} ({p})" for p, _, _, m in candidates) or "없음"))
        return cls(candidates)

    def ask_json(self, system, user, validate):
        """JSON으로 답하게 하고 validate를 통과한 값만 돌려준다. 모든 후보가 실패하면 None."""
        for candidate in list(self.candidates):
            provider, base, key, model = candidate
            messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
            for _ in range(2):
                try:
                    text = self.chat(base, key, model, messages)
                except Exception as e:
                    print(f"[경고] {provider} {model} 호출 실패, 다음 후보로 넘어갑니다: {e}")
                    self.candidates.remove(candidate)
                    break
                data = parse_json(text)
                result = validate(data) if data is not None else None
                if result is not None:
                    label = f"{model} ({provider})"
                    if label not in self.used:
                        self.used.append(label)
                    return result
                messages = messages + [{"role": "assistant", "content": text},
                                       {"role": "user", "content": RETRY_HINT}]
        return None
