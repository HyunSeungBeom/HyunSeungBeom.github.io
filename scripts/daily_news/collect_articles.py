"""GeekNews와 Hacker News에서 지난 하루 기사를 모은다"""

import re
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from html import unescape
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from . import net

GEEKNEWS_FEED = "https://feeds.feedburner.com/geeknews-feed"
HN_SEARCH = "https://hn.algolia.com/api/v1/search"
ATOM = "{http://www.w3.org/2005/Atom}"

# 요약 모델 없이 고를 때 개발 기사인지 가늠하는 말
DEV_WORDS_EN = re.compile(
    r"\b(?:ai|llm|gpt|claude|gemini|github|javascript|typescript|react|next\.js|rust|golang|python"
    r"|api|aws|kubernetes|docker|linux|cli|ide|open[- ]source|framework|library|database|browser"
    r"|security|vulnerability|compiler|frontend|backend|developer|programming)\b",
    re.IGNORECASE,
)
DEV_WORDS_KO = re.compile(
    r"에이전트|오픈소스|개발|프로그래밍|코드|코딩|브라우저|데이터베이스|클라우드|쿠버네티스"
    r"|리눅스|보안|취약점|프레임워크|라이브러리|터미널|에디터|인공지능|모델"
)


def strip_html(text):
    """HTML을 글자만 남긴 한 줄로 바꾼다."""
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", unescape(text)).strip()


def clean_link(url):
    """utm_로 시작하는 추적 파라미터를 뗀다."""
    parts = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_")]
    return urlunsplit(parts._replace(query=urlencode(query)))


def normalize_url(url):
    """같은 기사인지 비교하려고 http(s)·www·끝 슬래시·추적 파라미터를 뗀다."""
    parts = urlsplit(clean_link(url.strip()))
    host = parts.netloc.lower().removeprefix("www.")
    return urlunsplit(("", host, parts.path.rstrip("/"), parts.query, ""))


STOPWORDS = {"the", "and", "for", "with", "from", "that", "this", "your", "you", "are", "how", "why", "what",
             "new", "our", "its", "into", "now", "not", "can"}


def title_tokens(title):
    """제목의 영문·숫자 낱말. 한국어 제목에 섞인 고유명사(Kimi, K3.1 등)로 같은 소식인지 가늠한다."""
    words = re.findall(r"[a-z0-9][a-z0-9.+#-]*[a-z0-9+#]|[a-z0-9]", title.lower())
    return {w for w in words if w not in STOPWORDS and (len(w) >= 3 or any(c.isdigit() for c in w))}


def same_story(a, b):
    """두 제목이 같은 소식을 다루는지. 고유명사가 3개 이상 겹치면 같다고 본다."""
    return len(title_tokens(a) & title_tokens(b)) >= 3


def dev_score(item):
    """제목과 본문에 개발 관련 말이 몇 번 나오는지."""
    text = f"{item['title']} {item.get('text', '')}"
    return len(DEV_WORDS_EN.findall(text)) + len(DEV_WORDS_KO.findall(text))


def parse_geeknews(xml_bytes):
    """GeekNews Atom 피드를 글 목록으로 바꾼다."""
    root = ET.fromstring(xml_bytes)
    items = []
    for entry in root.findall(f"{ATOM}entry"):
        link = entry.find(f"{ATOM}link")
        content = entry.findtext(f"{ATOM}content") or ""
        items.append({
            "source": "GeekNews",
            "title": (entry.findtext(f"{ATOM}title") or "").strip(),
            "url": clean_link(link.get("href")) if link is not None else "",
            "published": entry.findtext(f"{ATOM}published") or entry.findtext(f"{ATOM}updated") or "",
            "text": strip_html(content)[:600],
            # 본문에 원문 주소가 있으면 HN과 겹치는 기사를 거를 때 쓴다(없는 글이 더 많다)
            "links": [u for u in re.findall(r"href=[\"'](https?://[^\"']+)", content) if "hada.io" not in u],
        })
    return items


def fetch_geeknews(now):
    """지난 24시간 GeekNews 글. 읽지 못하면 빈 목록."""
    try:
        res = net.get(GEEKNEWS_FEED)
        res.raise_for_status()
        items = parse_geeknews(res.content)
    except Exception as e:
        print(f"[경고] GeekNews를 읽지 못했습니다: {e}")
        return []
    since = now - timedelta(hours=24)
    recent = [it for it in items
              if it["published"] and datetime.fromisoformat(it["published"].replace("Z", "+00:00")) >= since]
    print(f"GeekNews 글 {len(recent)}개")
    return recent


def parse_hn(data, since_ts):
    """Algolia 검색 결과에서 since 이후 글을 점수 순으로."""
    items = []
    for hit in data.get("hits", []):
        if (hit.get("created_at_i") or 0) < since_ts or not hit.get("title"):
            continue
        discussion = f"https://news.ycombinator.com/item?id={hit['objectID']}"
        items.append({
            "source": "Hacker News",
            "title": hit["title"],
            "url": hit.get("url") or discussion,
            "discussion": discussion,
            "points": hit.get("points") or 0,
            "comments": hit.get("num_comments") or 0,
        })
    items.sort(key=lambda it: it["points"], reverse=True)
    return items


def fetch_hn(now):
    """지난 24시간 Hacker News 첫 화면 글. 읽지 못하면 빈 목록."""
    try:
        res = net.get(HN_SEARCH, params={"tags": "front_page", "hitsPerPage": 50})
        res.raise_for_status()
        items = parse_hn(res.json(), int((now - timedelta(hours=24)).timestamp()))
    except Exception as e:
        print(f"[경고] Hacker News를 읽지 못했습니다: {e}")
        return []
    print(f"Hacker News 글 {len(items)}개")
    return items


def fetch_article_text(url, limit=2000):
    """기사 본문 앞부분(<p> 문단). 읽지 못하면 빈 문자열."""
    try:
        res = net.get(url, timeout=10, retries=0, stream=True)
    except Exception:
        return ""
    try:
        if res.status_code != 200 or "html" not in res.headers.get("Content-Type", ""):
            return ""
        page = res.raw.read(1_000_000, decode_content=True).decode(res.encoding or "utf-8", errors="replace")
    except Exception:
        return ""
    finally:
        res.close()
    paragraphs = re.findall(r"<p[^>]*>(.*?)</p>", page, flags=re.S | re.I)
    return " ".join(strip_html(p) for p in paragraphs)[:limit]
