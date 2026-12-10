"""지난 기록(data/trends)으로 어제 순위, 연속 1위, 지난 며칠의 1위, 주간 합계를 낸다"""

import json
from datetime import timedelta
from pathlib import Path


def daily_url(day):
    return f"/posts/dev-news-{day:%Y%m%d}/"


def weekly_url(day):
    return f"/posts/weekly-{day:%Y%m%d}/"


def load(trends_dir, today, days):
    """today 전 days일 동안의 기록. 최근 날짜부터 [(날짜, 기록)]. 기록이 없는 날은 건너뛴다."""
    found = []
    for back in range(1, days + 1):
        day = today - timedelta(days=back)
        path = Path(trends_dir) / f"{day}.json"
        if path.exists():
            found.append((day, json.loads(path.read_text(encoding="utf-8"))))
    return found


def previous_ranks(history, today):
    """어제 AI 저장소 순위(이름 소문자 → 순위). 어제 기록이 없으면 None."""
    if not history or history[0][0] != today - timedelta(days=1):
        return None
    return {repo["name"].lower(): rank for rank, repo in enumerate(history[0][1]["repos"], 1)}


def leader_streak(name, history, today):
    """오늘 1위인 name이 며칠째 연속 1위인지(오늘 포함). 기록이 빈 날에서 끊긴다."""
    streak, day = 1, today
    for snap_day, snap in history:
        repos = snap["repos"]
        if snap_day != day - timedelta(days=1) or not repos or repos[0]["name"].lower() != name.lower():
            break
        streak, day = streak + 1, snap_day
    return streak


def recent_leaders(history, posts_dir):
    """기록마다 그날 1위와, 그날 글이 있으면 그 주소."""
    leaders = []
    for day, snap in history:
        if not snap["repos"]:
            continue
        top = snap["repos"][0]
        has_post = (Path(posts_dir) / f"{day}-dev-news-{day:%Y%m%d}.md").exists()
        leaders.append({"date": day, "name": top["name"], "forks_24h": top["forks_24h"],
                        "capped": top["capped"], "url": daily_url(day) if has_post else None})
    return leaders


def latest_weekly(posts_dir):
    """가장 최근 주간 묶음 글의 주소. 없으면 None."""
    files = sorted(Path(posts_dir).glob("*-weekly-*.md"))
    if not files:
        return None
    return f"/posts/weekly-{files[-1].stem.rsplit('-', 1)[-1]}/"


def weekly_totals(history):
    """여러 날의 24시간 새 fork를 저장소별로 더한다. 많은 순, 같으면 Top 5에 든 날·최고 순위·이름 순."""
    totals = {}
    for day, snap in sorted(history, key=lambda item: item[0]):
        for rank, repo in enumerate(snap["repos"], 1):
            total = totals.setdefault(repo["name"].lower(), {
                "name": repo["name"], "forks_week": 0, "capped": False, "days_top5": 0, "best_rank": rank,
            })
            total["forks_week"] += repo["forks_24h"]
            total["capped"] = total["capped"] or repo["capped"]
            total["days_top5"] += rank <= 5
            total["best_rank"] = min(total["best_rank"], rank)
            total["stars"] = repo["stars"]  # 날짜순으로 돌아서 마지막 값이 가장 최근 star 수
    return sorted(totals.values(),
                  key=lambda t: (-t["forks_week"], -t["days_top5"], t["best_rank"], t["name"].lower()))
