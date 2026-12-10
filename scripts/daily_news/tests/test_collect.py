import json
from datetime import date, datetime, timezone
from pathlib import Path

from scripts.daily_news import collect_articles, collect_github

FIXTURES = Path(__file__).parent / "fixtures"
SINCE = datetime(2026, 12, 9, 0, 0, tzinfo=timezone.utc)


def forks(*times):
    return [{"created_at": t} for t in times]


def test_parse_trending_reads_names_and_stars_today():
    repos = collect_github.parse_trending((FIXTURES / "trending_daily.html").read_text(encoding="utf-8"))
    assert [r["name"] for r in repos] == ["magnitudedev/magnitude", "BitterSecurity/Decepticon", "unslothai/unsloth"]
    assert repos[0]["stars_gained"] == 1598


def test_parse_trending_returns_empty_when_layout_changes():
    assert collect_github.parse_trending("<html><body>다른 페이지</body></html>") == []


def test_count_since_counts_boundary_and_stops_at_older_fork():
    newest_first = forks("2026-12-09T05:00:00Z", "2026-12-09T00:00:00Z", "2026-12-08T23:59:59Z", "2026-12-09T03:00:00Z")
    assert collect_github.count_since(newest_first, SINCE) == (2, True)
    assert collect_github.count_since(forks("2026-12-09T05:00:00Z"), SINCE) == (1, False)


def test_count_recent_forks_pages_until_older_fork(monkeypatch):
    pages = {1: forks(*["2026-12-09T10:00:00Z"] * 100), 2: forks(*["2026-12-09T02:00:00Z"] * 30, "2026-12-08T10:00:00Z")}
    monkeypatch.setattr(collect_github, "api_get", lambda path, token, params=None, raw=False: pages.get(params["page"], []))
    assert collect_github.count_recent_forks("o/r", None, SINCE) == (130, False)


def test_count_recent_forks_caps_at_max_pages(monkeypatch):
    full_page = forks(*["2026-12-09T10:00:00Z"] * 100)
    monkeypatch.setattr(collect_github, "api_get", lambda path, token, params=None, raw=False: full_page)
    assert collect_github.count_recent_forks("o/r", None, SINCE) == (1000, True)


def test_merge_candidates_keeps_priority_dedupes_and_limits():
    merged = collect_github.merge_candidates([["a/x", "b/y"], ["A/X", "c/z"], ["d/w"]], limit=3)
    assert merged == ["a/x", "b/y", "c/z"]


def test_is_ai_repo_uses_topics_then_description():
    assert collect_github.is_ai_repo({"name": "magnitude", "description": "Open source inference engine", "topics": []})
    assert collect_github.is_ai_repo({"name": "x", "description": "", "topics": ["mcp"]})
    assert not collect_github.is_ai_repo({"name": "rancher", "description": "Complete container management platform",
                                          "topics": ["kubernetes"]})
    assert not collect_github.is_ai_repo({"name": "ssh-agent", "description": "An SSH agent", "topics": []})


def test_load_watchlist_reads_only_recent_days(tmp_path):
    (tmp_path / "2026-12-09.json").write_text(json.dumps({"top": ["a/x", "b/y"]}))
    (tmp_path / "2026-11-01.json").write_text(json.dumps({"top": ["old/z"]}))
    assert collect_github.load_watchlist(tmp_path, date(2026, 12, 10)) == ["a/x", "b/y"]


def test_readme_excerpt_keeps_text_only():
    raw = "# Title\n<!-- hidden -->\n![badge](https://img.example/b.svg)\nSee [docs](https://x.example) <b>now</b>\n\n\nEnd"
    text = collect_github.readme_excerpt(raw)
    assert "See docs" in text and "End" in text
    assert "https" not in text and "hidden" not in text and "<b>" not in text


def test_fork_signals(monkeypatch):
    responses = {
        "repos/o/r/community/profile": {"files": {"contributing": {"url": "u"}}},
        "repos/o/r/releases/latest": {"published_at": "2026-12-08T10:00:00Z"},
    }
    monkeypatch.setattr(collect_github, "api_get_or_none", lambda path, token: responses.get(path))
    meta = {"stargazers_count": 1000, "forks_count": 250, "is_template": False,
            "license": {"spdx_id": "MIT"}, "created_at": "2025-10-30T00:00:00Z"}
    readme = "[![Deploy](https://vercel.com/new/clone?repository-url=x)](https://vercel.com/new/clone)"
    assert collect_github.fork_signals("o/r", meta, readme, None, 0.104) == {
        "template": False, "deploy_button": True, "fork_hint": False, "contributing": True,
        "ratio": 0.25, "median_ratio": 0.1, "license": "MIT", "latest_release": "2026-12-08", "created": "2025-10-30",
    }


def test_parse_geeknews_drops_tracking_params():
    items = collect_articles.parse_geeknews((FIXTURES / "geeknews.xml").read_bytes())
    assert len(items) == 4
    assert items[0]["title"] == "오클랜드, 교실에 공기청정기 설치한 뒤 학생 결석 줄어"
    assert items[0]["url"] == "https://news.hada.io/topic?id=38701"
    assert items[0]["published"].startswith("2026-12-10T08:32:25")
    assert "<" not in items[0]["text"]


def test_parse_geeknews_keeps_original_links_from_content():
    items = collect_articles.parse_geeknews((FIXTURES / "geeknews.xml").read_bytes())
    assert all("hada.io" not in u for it in items for u in it["links"])
    assert any(it["links"] for it in items)


def test_normalize_url_ignores_scheme_www_slash_and_tracking():
    same = collect_articles.normalize_url("https://www.Example.com/post/?utm_source=x")
    assert same == collect_articles.normalize_url("http://example.com/post")
    assert same != collect_articles.normalize_url("https://example.com/post?id=2")


def test_parse_hn_sorts_by_points_and_drops_old_items():
    data = json.loads((FIXTURES / "hn_front.json").read_text())
    items = collect_articles.parse_hn(data, since_ts=0)
    assert [it["points"] for it in items] == sorted((it["points"] for it in items), reverse=True)
    assert all(it["discussion"].startswith("https://news.ycombinator.com/item?id=") for it in items)
    newest = max(hit["created_at_i"] for hit in data["hits"])
    assert collect_articles.parse_hn(data, since_ts=newest + 1) == []
