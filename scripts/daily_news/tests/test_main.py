import argparse
import json
from datetime import datetime

from scripts.daily_news import collect_articles, collect_github, config, main

THURSDAY = datetime(2026, 12, 10, 6, 31, tzinfo=config.KST)
MONDAY = datetime(2026, 12, 14, 6, 31, tzinfo=config.KST)
REPO = {"name": "o/r", "description": "d", "topics": [], "language": "Go", "stars": 10, "forks": 1, "forks_24h": 5,
        "capped": False, "stars_today": None, "created": "2025-01-01", "meta": {}}
SIGNALS = {"template": False, "deploy_button": False, "fork_hint": False, "contributing": False, "ratio": 0.1,
           "median_ratio": 0.1, "license": "MIT", "latest_release": "2026-12-01", "created": "2025-01-01"}
HN_ITEM = {"title": "T", "url": "https://e.example", "discussion": "https://news.ycombinator.com/item?id=1",
           "points": 10, "comments": 1}


def args(tmp_path, **overrides):
    values = {"dry_run": False, "no_llm": True, "out": str(tmp_path / "out"), "force": False}
    values.update(overrides)
    return argparse.Namespace(**values)


def fake_sources(monkeypatch, repos, hn=()):
    monkeypatch.setattr(collect_github, "collect", lambda token, now, trends_dir: (list(repos), 50))
    monkeypatch.setattr(collect_github, "fetch_readme", lambda name, token: "")
    monkeypatch.setattr(collect_github, "fork_signals", lambda *a: SIGNALS)
    monkeypatch.setattr(collect_articles, "fetch_geeknews", lambda now: [])
    monkeypatch.setattr(collect_articles, "fetch_hn", lambda now: [dict(it) for it in hn])


def write_snapshot(root, day, names):
    trends = root / "data" / "trends"
    trends.mkdir(parents=True, exist_ok=True)
    repos = [dict(REPO, name=n, forks_24h=10 - i) for i, n in enumerate(names)]
    (trends / f"{day}.json").write_text(json.dumps({"date": day, "top": names, "repos": repos}), encoding="utf-8")


def test_writes_post_and_snapshot_then_skips_the_same_day(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [REPO])
    assert main.run(tmp_path, args(tmp_path), THURSDAY) == 0
    post = tmp_path / "_posts" / "2026-12-10-dev-news-20261210.md"
    snapshot = tmp_path / "data" / "trends" / "2026-12-10.json"
    assert "오늘 fork 1위는 r(+5)입니다." in post.read_text(encoding="utf-8")
    assert json.loads(snapshot.read_text(encoding="utf-8"))["repos"][0]["forks_24h"] == 5

    post.write_text("손으로 고친 글", encoding="utf-8")
    assert main.run(tmp_path, args(tmp_path), THURSDAY) == 0
    assert post.read_text(encoding="utf-8") == "손으로 고친 글"


def test_uses_yesterday_for_rank_streak_and_links(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [REPO, dict(REPO, name="a/new")])
    write_snapshot(tmp_path, "2026-12-09", ["o/r", "b/old"])
    (tmp_path / "_posts").mkdir()
    (tmp_path / "_posts" / "2026-12-09-dev-news-20261209.md").write_text("어제 글", encoding="utf-8")
    assert main.run(tmp_path, args(tmp_path), THURSDAY) == 0
    post = (tmp_path / "_posts" / "2026-12-10-dev-news-20261210.md").read_text(encoding="utf-8")
    assert 'title: "r, 2일째 fork 1위 · 12/10"' in post
    assert "| +5 | 10 | Go | 1위 |" in post
    assert "| 새로 |" in post
    assert "- 12/9(수) r +10 · [그날 글](/posts/dev-news-20261209/)" in post


def test_dry_run_writes_only_to_out_folder(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [REPO])
    assert main.run(tmp_path, args(tmp_path, dry_run=True), THURSDAY) == 0
    assert (tmp_path / "out" / "2026-12-10-dev-news-20261210.md").exists()
    assert not (tmp_path / "_posts").exists()
    assert not (tmp_path / "data").exists()


def test_fails_without_github_ranking_even_if_articles_exist(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [], hn=[HN_ITEM])
    assert main.run(tmp_path, args(tmp_path), THURSDAY) == 1
    assert not (tmp_path / "_posts").exists()


def test_monday_adds_weekly_digest_when_enough_days(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [REPO])
    for day in ("2026-12-10", "2026-12-11", "2026-12-13"):
        write_snapshot(tmp_path, day, ["o/r", "b/old"])
    assert main.run(tmp_path, args(tmp_path), MONDAY) == 0
    weekly = (tmp_path / "_posts" / "2026-12-14-weekly-20261214.md").read_text(encoding="utf-8")
    assert 'title: "지난주 가장 많이 fork된 AI 도구 2개 · 12/7~12/13"' in weekly
    assert '| <span class="rank">1</span> | [o/r](https://github.com/o/r) | +30 | 3일 | 10 |' in weekly
    assert (tmp_path / "_posts" / "2026-12-14-dev-news-20261214.md").exists()


def test_monday_skips_weekly_digest_with_too_few_days(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [REPO])
    write_snapshot(tmp_path, "2026-12-13", ["o/r"])
    assert main.run(tmp_path, args(tmp_path), MONDAY) == 0
    assert not list((tmp_path / "_posts").glob("*-weekly-*.md"))


def test_weekly_is_kept_even_if_daily_fails_on_monday(monkeypatch, tmp_path):
    fake_sources(monkeypatch, [])
    for day in ("2026-12-10", "2026-12-11", "2026-12-12"):
        write_snapshot(tmp_path, day, ["o/r"])
    out = tmp_path / "github_output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    assert main.run(tmp_path, args(tmp_path), MONDAY) == 1
    assert (tmp_path / "_posts" / "2026-12-14-weekly-20261214.md").exists()
    assert out.read_text() == "post_written=true\n"
