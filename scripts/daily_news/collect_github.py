"""GitHub에서 후보 저장소를 모으고 지난 24시간 동안 생긴 fork 수를 센다"""

import json
import re
from datetime import datetime, timedelta
from pathlib import Path

from . import config, net

API = "https://api.github.com"
TRENDING = "https://github.com/trending"

DEPLOY_BUTTON = re.compile(
    r"vercel\.com/new/clone|deploy\.workers\.cloudflare\.com|app\.netlify\.com/start/deploy"
    r"|railway\.(?:app|com)/(?:new|template|deploy)|render\.com/deploy|heroku\.com/deploy"
    r"|cloud\.digitalocean\.com/apps/new",
    re.IGNORECASE,
)
FORK_HINT = re.compile(
    r"\bfork (?:this|the) (?:repo|repository|project)\b|\bfork it\b|\buse this template\b",
    re.IGNORECASE,
)


def parse_time(value):
    """GitHub의 ISO 시각(끝이 Z)을 datetime으로 바꾼다."""
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def api_get(path, token, params=None, raw=False):
    """GitHub REST API를 읽는다. 없으면(404) None."""
    headers = {
        "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    res = net.get(f"{API}/{path}", headers=headers, params=params)
    if res.status_code == 404:
        return None
    res.raise_for_status()
    return res.text if raw else res.json()


def api_get_or_none(path, token):
    """실패해도 글 전체를 멈추지 않아도 되는 보조 정보용."""
    try:
        return api_get(path, token)
    except Exception as e:
        print(f"[경고] {path}를 읽지 못했습니다: {e}")
        return None


def parse_trending(page):
    """트렌딩 HTML에서 저장소 이름과 그 기간에 받은 star 수를 꺼낸다."""
    repos = []
    for block in page.split('<article class="Box-row">')[1:]:
        name = re.search(r'<h2[^>]*>\s*<a[^>]*href="/([^"/]+/[^"/]+)"', block)
        if not name:
            continue
        gained = re.search(r"([\d,]+) stars (?:today|this week)", block)
        repos.append({
            "name": name.group(1),
            "stars_gained": int(gained.group(1).replace(",", "")) if gained else None,
        })
    return repos


def fetch_trending(since):
    """since는 daily나 weekly. 비공식 HTML이라 읽지 못하면 빈 목록을 돌려준다."""
    try:
        res = net.get(TRENDING, params={"since": since})
        res.raise_for_status()
        repos = parse_trending(res.text)
        if not repos:
            print(f"[경고] 트렌딩({since}) 페이지 구조가 바뀐 것 같습니다.")
        return repos
    except Exception as e:
        print(f"[경고] 트렌딩({since})을 읽지 못했습니다: {e}")
        return []


def search_repos(query, token, per_page):
    """검색 API로 저장소 이름을 star 순으로 받는다."""
    try:
        params = {"q": query, "sort": "stars", "order": "desc", "per_page": per_page}
        data = api_get("search/repositories", token, params)
        return [item["full_name"] for item in (data or {}).get("items", [])]
    except Exception as e:
        print(f"[경고] 검색 실패({query}): {e}")
        return []


def search_candidates(token, today):
    """AI 토픽 저장소 중 7일 안에 push된 것과, 30일 안에 만들어진 인기 저장소."""
    week_ago = (today - timedelta(days=7)).isoformat()
    month_ago = (today - timedelta(days=30)).isoformat()
    names = []
    for topic in config.SEARCH_TOPICS:
        names += search_repos(f"topic:{topic} pushed:>={week_ago} stars:>=300", token, 15)
    names += search_repos(f"created:>={month_ago} stars:>=300", token, 30)
    return names


def load_watchlist(trends_dir, today):
    """최근 기록에서 순위권에 들었던 저장소. 하루 반짝한 저장소를 며칠 더 지켜본다."""
    names = []
    for days in range(1, config.WATCH_DAYS + 1):
        path = Path(trends_dir) / f"{today - timedelta(days=days)}.json"
        if path.exists():
            names += json.loads(path.read_text(encoding="utf-8")).get("top", [])[: config.WATCH_TOP]
    return names


def merge_candidates(groups, limit):
    """앞 목록을 먼저 넣고, 대소문자만 다른 같은 이름은 한 번만 넣는다."""
    seen, merged = set(), []
    for names in groups:
        for name in names:
            if name.lower() not in seen and len(merged) < limit:
                seen.add(name.lower())
                merged.append(name)
    return merged


def is_ai_repo(meta):
    """토픽이나 이름·설명으로 AI 도구인지 본다."""
    if set(meta.get("topics") or []) & config.AI_TOPICS:
        return True
    return bool(config.AI_KEYWORDS.search(f"{meta.get('name') or ''} {meta.get('description') or ''}"))


def count_since(forks, since):
    """최신순 fork 목록에서 since 이후에 생긴 수. 더 오래된 fork를 만나면 다 셌다고 알린다."""
    count = 0
    for fork in forks:
        if parse_time(fork["created_at"]) < since:
            return count, True
        count += 1
    return count, False


def count_recent_forks(name, token, since):
    """지난 24시간 새 fork 수. 최대 쪽수를 다 넘겨도 끝나지 않으면 capped가 True다."""
    total = 0
    for page in range(1, config.MAX_FORK_PAGES + 1):
        params = {"sort": "newest", "per_page": 100, "page": page}
        forks = api_get(f"repos/{name}/forks", token, params) or []
        count, done = count_since(forks, since)
        total += count
        if done or len(forks) < 100:
            return total, False
    return total, True


def collect(token, now, trends_dir):
    """후보를 모아 AI 저장소만 24시간 fork 수를 센다. (fork 순 AI 저장소 목록, 후보 수)."""
    since = now - timedelta(hours=24)
    daily = fetch_trending("daily")
    weekly = fetch_trending("weekly")
    gained = {r["name"].lower(): r["stars_gained"] for r in daily}
    names = merge_candidates([
        [r["name"] for r in daily],
        [r["name"] for r in weekly],
        load_watchlist(trends_dir, now.date()),
        search_candidates(token, now.date()),
    ], config.MAX_CANDIDATES)
    print(f"후보 저장소 {len(names)}개")

    repos = []
    for name in names:
        try:
            meta = api_get(f"repos/{name}", token)
            if not meta or meta.get("archived") or not is_ai_repo(meta):
                continue
            forks_24h, capped = count_recent_forks(meta["full_name"], token, since)
        except Exception as e:
            print(f"[경고] {name}을 읽지 못했습니다: {e}")
            continue
        repos.append({
            "name": meta["full_name"],
            "description": meta.get("description") or "",
            "topics": meta.get("topics") or [],
            "language": meta.get("language") or "",
            "stars": meta.get("stargazers_count") or 0,
            "forks": meta.get("forks_count") or 0,
            "forks_24h": forks_24h,
            "capped": capped,
            "stars_today": gained.get(name.lower()),
            "created": (meta.get("created_at") or "")[:10],
            "meta": meta,
        })
    repos.sort(key=lambda r: (r["forks_24h"], r["stars_today"] or 0), reverse=True)
    print(f"AI 저장소 {len(repos)}개의 fork 수를 셌습니다")
    return repos, len(names)


def fetch_readme(name, token):
    """README 원문. 없거나 읽지 못하면 빈 문자열."""
    try:
        return api_get(f"repos/{name}/readme", token, raw=True) or ""
    except Exception as e:
        print(f"[경고] {name} README를 읽지 못했습니다: {e}")
        return ""


def readme_excerpt(readme, limit=4000):
    """요약 모델에 줄 README 앞부분. 그림, HTML, 링크 주소는 빼고 글자만 남긴다."""
    text = re.sub(r"<!--.*?-->", " ", readme, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return text.strip()[:limit]


def fork_signals(name, meta, readme, token, median_ratio):
    """'왜 fork하나'의 근거로 쓸 신호를 코드로 뽑는다."""
    profile = api_get_or_none(f"repos/{name}/community/profile", token) or {}
    release = api_get_or_none(f"repos/{name}/releases/latest", token) or {}
    stars = meta.get("stargazers_count") or 0
    license_id = (meta.get("license") or {}).get("spdx_id")
    return {
        "template": bool(meta.get("is_template")),
        "deploy_button": bool(DEPLOY_BUTTON.search(readme)),
        "fork_hint": bool(FORK_HINT.search(readme)),
        "contributing": bool((profile.get("files") or {}).get("contributing")),
        "ratio": round((meta.get("forks_count") or 0) / stars, 2) if stars else None,
        "median_ratio": round(median_ratio, 2),
        "license": license_id if license_id and license_id != "NOASSERTION" else None,
        "latest_release": (release.get("published_at") or "")[:10] or None,
        "created": (meta.get("created_at") or "")[:10],
    }
