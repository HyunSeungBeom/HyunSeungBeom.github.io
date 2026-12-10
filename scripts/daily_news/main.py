"""매일 아침 개발뉴스 글을 만든다. 월요일에는 지난주 묶음도 만든다

    python -m scripts.daily_news             # _posts와 data/trends에 쓴다
    python -m scripts.daily_news --dry-run   # dry-run-output 폴더에만 쓴다
    python -m scripts.daily_news --no-llm    # 요약 모델 없이 숫자와 링크만으로 쓴다

GitHub fork 순위를 모으지 못하면 실패(종료 코드 1)로 끝난다. 순위가 이 글만의 정보이고,
기사만 옮겨 붙인 글은 검색엔진이 피드 재게시로 볼 수 있어서다.
요약 모델이 모두 실패해도 글은 올라간다. 그래야 커밋이 끊기지 않아
GitHub가 60일 비활성으로 예약 실행을 끄는 일도 생기지 않는다.
"""

import argparse
import json
import os
import statistics
from datetime import datetime, timedelta
from pathlib import Path

from . import collect_articles, collect_github, config, history, llm, render, writing

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_KEYS = ("name", "stars", "forks", "forks_24h", "capped", "stars_today", "language", "created")
WEEKLY_MIN_DAYS = 3  # 지난주 기록이 이보다 적으면 주간 묶음을 건너뛴다


def snapshot_json(now, repos):
    """그날 센 AI 저장소 기록. 한 줄에 저장소 하나씩 두어 diff를 읽기 쉽게 한다."""
    rows = ",\n".join("  " + json.dumps({k: r[k] for k in SNAPSHOT_KEYS}, ensure_ascii=False) for r in repos)
    head = json.dumps({
        "date": now.date().isoformat(),
        "collected_at": now.isoformat(timespec="minutes"),
        "top": [r["name"] for r in repos[: config.WATCH_TOP]],
    }, ensure_ascii=False)
    return head[:-1] + ',\n "repos": [\n' + rows + "\n ]}\n"


def build(now, token, use_llm, root):
    """그날 글과 기록을 만든다. GitHub 순위를 모으지 못하면 None."""
    trends_dir = root / "data" / "trends"
    repos, candidate_count = collect_github.collect(token, now, trends_dir)
    if not repos:
        return None
    past = history.load(trends_dir, now.date(), 7)
    geeknews = collect_articles.fetch_geeknews(now)
    hn = collect_articles.fetch_hn(now)

    writer = llm.Writer.from_env() if use_llm else llm.Writer([])
    top = repos[: config.TOP_N]
    ratios = [r["forks"] / r["stars"] for r in repos if r["stars"] >= 100]
    median_ratio = statistics.median(ratios) if ratios else 0.0

    why, signals = {}, {}
    for repo in top[: config.WHY_N]:
        readme = collect_github.fetch_readme(repo["name"], token)
        signals[repo["name"]] = collect_github.fork_signals(repo["name"], repo["meta"], readme, token, median_ratio)
        result = writing.write_why(writer, repo, signals[repo["name"]], collect_github.readme_excerpt(readme))
        if result:
            why[repo["name"]] = result

    picked_geeknews = writing.pick_geeknews(writer, geeknews)
    picked_hn = writing.pick_hn(writer, hn, picked_geeknews)
    leader = top[0]
    post = render.render_post({
        "now": now,
        "top": top,
        "why": why,
        "signals": signals,
        "why_n": config.WHY_N,
        "geeknews": picked_geeknews,
        "hn": picked_hn,
        "lede": writing.write_lede(writer, top, picked_geeknews + picked_hn),
        "models": writer.used,
        "candidates": candidate_count,
        "ai_count": len(repos),
        "prev_ranks": history.previous_ranks(past, now.date()),
        "streak": history.leader_streak(leader["name"], past, now.date()),
        "tagline": (why.get(leader["name"]) or {}).get("tagline") or render.fallback_tagline(leader),
        "leaders": history.recent_leaders(past, root / "_posts"),
        "weekly_url": history.latest_weekly(root / "_posts"),
    })
    return post, snapshot_json(now, repos)


def build_weekly(now, root):
    """지난주(월~일) 기록을 더한 순위 글. 기록이 모자라면 None."""
    week = history.load(root / "data" / "trends", now.date(), 7)
    if len(week) < WEEKLY_MIN_DAYS:
        return None
    totals = history.weekly_totals(week)[:10]
    return render.render_weekly({
        "now": now,
        "start": now.date() - timedelta(days=7),
        "end": now.date() - timedelta(days=1),
        "totals": totals,
        "days": len(week),
        "leaders": sorted(history.recent_leaders(week, root / "_posts"), key=lambda d: d["date"]),
    })


def write_output(key, value):
    """GitHub Actions의 다음 단계가 읽을 값."""
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def run(root, args, now=None):
    now = now or datetime.now(config.KST)
    out = Path(args.out)
    post_dir = out if args.dry_run else root / "_posts"
    written = []

    # 글 주소는 파일 이름에서 날짜를 뺀 부분(/posts/:title/)이라, 날짜를 한 번 더 넣어야 날마다 주소가 다르다
    if now.weekday() == 0:
        weekly_path = post_dir / f"{now:%Y-%m-%d}-weekly-{now:%Y%m%d}.md"
        if weekly_path.exists() and not args.force:
            print(f"이번 주 묶음이 이미 있어 건너뜁니다: {weekly_path.name}")
        else:
            weekly = build_weekly(now, root)
            if weekly:
                post_dir.mkdir(parents=True, exist_ok=True)
                weekly_path.write_text(weekly, encoding="utf-8")
                written.append(weekly_path)
                print(f"주간 묶음을 만들었습니다: {weekly_path}")
            else:
                print(f"지난주 기록이 {WEEKLY_MIN_DAYS}일보다 적어 주간 묶음을 건너뜁니다.")

    daily_path = post_dir / f"{now:%Y-%m-%d}-dev-news-{now:%Y%m%d}.md"
    status = 0
    if daily_path.exists() and not args.force:
        print(f"오늘 글이 이미 있어 건너뜁니다: {daily_path.name}")
    else:
        result = build(now, os.environ.get("GITHUB_TOKEN"), not args.no_llm, root)
        if result is None:
            print("[실패] GitHub에서 AI 저장소 fork 순위를 모으지 못했습니다.")
            status = 1
        else:
            post, snapshot = result
            snapshot_dir = out if args.dry_run else root / "data" / "trends"
            post_dir.mkdir(parents=True, exist_ok=True)
            snapshot_dir.mkdir(parents=True, exist_ok=True)
            daily_path.write_text(post, encoding="utf-8")
            (snapshot_dir / f"{now:%Y-%m-%d}.json").write_text(snapshot, encoding="utf-8")
            written.append(daily_path)
            print(f"글을 만들었습니다: {daily_path}")

    # 실패해도 이미 만든 주간 묶음은 커밋되도록 알린다(워크플로가 실패 알림도 따로 보낸다)
    write_output("post_written", "true" if written else "false")
    return status


def main(argv=None):
    parser = argparse.ArgumentParser(description="매일 아침 개발뉴스 글을 만든다")
    parser.add_argument("--dry-run", action="store_true", help="_posts 대신 --out 폴더에 쓴다")
    parser.add_argument("--no-llm", action="store_true", help="요약 모델 없이 숫자와 링크만으로 쓴다")
    parser.add_argument("--out", default="dry-run-output", help="--dry-run일 때 결과를 둘 폴더")
    parser.add_argument("--force", action="store_true", help="오늘 글이 있어도 다시 만든다")
    return run(ROOT, parser.parse_args(argv))
