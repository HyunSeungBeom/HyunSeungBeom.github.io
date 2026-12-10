from scripts.daily_news import llm, writing

GOOD_WHY = ('{"tagline": "학습하는 에이전트 메모리", "what": "에이전트 기억 도구입니다.", '
            '"why": "고쳐 쓰려고 fork합니다.", "try": "pip로 설치합니다."}')
SOURCE = "지난 24시간 동안 새 fork 341개, 만든 날 2025-10-30"


def check_why(data):
    return writing.check_why(data, SOURCE)


def test_is_korean():
    assert llm.is_korean("React 기반 도구입니다.")
    assert not llm.is_korean("更新된 도구입니다.")
    assert not llm.is_korean("This is English only.")


def test_clean_removes_urls_and_emphasis():
    assert llm.clean("**굵게** 보세요 https://evil.example `코드`") == "굵게 보세요 코드"


def test_numbers_must_come_from_the_source():
    assert writing.numbers_ok("하루에 341개가 늘었습니다.", SOURCE)
    assert writing.numbers_ok("지난 24시간 동안 늘었습니다.", SOURCE)
    assert not writing.numbers_ok("star가 5,000개를 넘었습니다.", SOURCE)


def test_check_why_keeps_the_answer_when_only_the_tagline_is_bad():
    data = {"tagline": "아주아주 길어서 제목에 넣기 어려운 이름표입니다 정말로", "what": "도구입니다.",
            "why": "고쳐 쓰려고 fork합니다.", "try": "설치합니다."}
    assert check_why(data)["tagline"] is None
    assert check_why(dict(data, what="star 9,999개짜리 도구입니다.")) is None


def test_pick_groq_models_skips_retired_and_non_chat_models():
    available = ["whisper-large-v3", "openai/gpt-oss-20b", "meta-llama/llama-prompt-guard-2-22m", "qwen/qwen3.8-27b"]
    assert llm.pick_groq_models(available) == ["openai/gpt-oss-20b", "qwen/qwen3.8-27b"]


def test_pick_groq_models_falls_back_to_other_chat_models():
    assert llm.pick_groq_models(["vendor/new-model", "whisper-large-v3"]) == ["vendor/new-model"]


def test_pick_gemini_models_prefers_newer_full_flash():
    available = ["models/gemini-2.5-flash", "models/gemini-3.0-flash-lite", "models/gemini-3.0-flash",
                 "models/text-embedding-004", "models/gemini-3.0-flash-image"]
    assert llm.pick_gemini_models(available) == ["gemini-3.0-flash", "gemini-3.0-flash-lite"]


def test_writer_skips_a_retired_model_for_the_rest_of_the_run():
    calls = []

    def chat(base, key, model, messages):
        calls.append(model)
        if model == "retired":
            raise RuntimeError("404 model_not_found")
        return GOOD_WHY

    writer = llm.Writer([("Groq", "b", "k", "retired"), ("Groq", "b", "k", "alive")], chat=chat)
    assert writer.ask_json("s", "u", check_why)["tagline"] == "학습하는 에이전트 메모리"
    writer.ask_json("s", "u", check_why)
    assert calls == ["retired", "alive", "alive"]
    assert writer.used == ["alive (Groq)"]


def test_writer_retries_once_when_answer_has_hanja():
    answers = iter(['{"what": "更新 도구", "why": "이유입니다.", "try": "설치합니다."}', GOOD_WHY])
    writer = llm.Writer([("Groq", "b", "k", "m")], chat=lambda *a: next(answers))
    assert writer.ask_json("s", "u", check_why)["what"] == "에이전트 기억 도구입니다."


def test_writer_gives_up_after_two_bad_answers_per_model():
    writer = llm.Writer([("Groq", "b", "k", "m")], chat=lambda *a: "JSON이 아닌 답")
    assert writer.ask_json("s", "u", check_why) is None
    assert writer.used == []


def test_writer_without_candidates_returns_none():
    assert llm.Writer([]).ask_json("s", "u", check_why) is None


def test_check_picks_rejects_out_of_range_duplicates_and_non_korean():
    data = {"picks": [
        {"index": 9, "summary": "범위 밖입니다."},
        {"index": 0, "summary": "첫째 요약입니다."},
        {"index": 0, "summary": "중복입니다."},
        {"index": 2, "summary": "English only"},
        {"index": 1, "summary": "둘째 요약입니다."},
    ]}
    assert writing.check_picks(data, 2, 3, False, SOURCE) == [
        {"index": 0, "summary": "첫째 요약입니다.", "title_ko": None},
        {"index": 1, "summary": "둘째 요약입니다.", "title_ko": None},
    ]
    assert writing.check_picks(data, 3, 3, False, SOURCE) is None


def test_pick_hn_drops_stories_geeknews_already_covered():
    geeknews = [{"title": "글", "links": ["https://www.example.com/post/"]}]
    hn = [
        {"title": "Same story", "url": "https://example.com/post?utm_source=x", "points": 500, "comments": 1},
        {"title": "Other", "url": "https://other.example/a", "points": 100, "comments": 1},
    ]
    picked = writing.pick_hn(llm.Writer([]), hn, geeknews)
    assert [it["title"] for it in picked] == ["Other"]


def test_pick_hn_drops_the_same_story_by_title_when_urls_are_unknown():
    geeknews = [{"title": "Kimi K3.1 Pro, 모의 기업망 공격 평가에서 Claude Mythos 5와 비슷한 성능 보여", "links": []}]
    hn = [
        {"title": "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges",
         "url": "https://www.aisi.gov.uk/blog/kimi", "points": 370, "comments": 1},
        {"title": "The internet needs new locks. Don't let NSA pick them",
         "url": "https://soghoian.net/blog/locks", "points": 868, "comments": 1},
    ]
    picked = writing.pick_hn(llm.Writer([]), hn, geeknews)
    assert [it["title"] for it in picked] == ["The internet needs new locks. Don't let NSA pick them"]
