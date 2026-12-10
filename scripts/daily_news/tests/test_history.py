import json
from datetime import date

from scripts.daily_news import history

TODAY = date(2026, 12, 10)


def snap(*names, forks=10):
    return {"repos": [{"name": n, "stars": 100 + i, "forks_24h": forks - i, "capped": False}
                      for i, n in enumerate(names)]}


def write(folder, day, data):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{day}.json").write_text(json.dumps(data), encoding="utf-8")


def test_load_skips_missing_days_and_returns_newest_first(tmp_path):
    write(tmp_path, "2026-12-09", snap("a/x"))
    write(tmp_path, "2026-12-07", snap("b/y"))
    write(tmp_path, "2026-12-01", snap("old/z"))
    assert [day for day, _ in history.load(tmp_path, TODAY, 7)] == [date(2026, 12, 9), date(2026, 12, 7)]


def test_previous_ranks_needs_yesterday():
    assert history.previous_ranks([(date(2026, 12, 9), snap("a/X", "b/y"))], TODAY) == {"a/x": 1, "b/y": 2}
    assert history.previous_ranks([(date(2026, 12, 8), snap("a/x"))], TODAY) is None
    assert history.previous_ranks([], TODAY) is None


def test_leader_streak_stops_at_a_gap_or_another_leader():
    past = [(date(2026, 12, 9), snap("a/x")), (date(2026, 12, 8), snap("a/x")), (date(2026, 12, 7), snap("b/y"))]
    assert history.leader_streak("A/X", past, TODAY) == 3
    gap = [(date(2026, 12, 9), snap("a/x")), (date(2026, 12, 7), snap("a/x"))]
    assert history.leader_streak("a/x", gap, TODAY) == 2
    assert history.leader_streak("c/z", past, TODAY) == 1


def test_recent_leaders_link_only_existing_posts(tmp_path):
    (tmp_path / "2026-12-09-dev-news-20261209.md").write_text("글", encoding="utf-8")
    past = [(date(2026, 12, 9), snap("a/x")), (date(2026, 12, 8), snap("b/y"))]
    leaders = history.recent_leaders(past, tmp_path)
    assert [(l["name"], l["url"]) for l in leaders] == [("a/x", "/posts/dev-news-20261209/"), ("b/y", None)]


def test_latest_weekly(tmp_path):
    assert history.latest_weekly(tmp_path) is None
    (tmp_path / "2026-12-07-weekly-20261207.md").write_text("", encoding="utf-8")
    (tmp_path / "2026-12-14-weekly-20261214.md").write_text("", encoding="utf-8")
    assert history.latest_weekly(tmp_path) == "/posts/weekly-20261214/"


def test_weekly_totals_add_forks_and_count_top5_days():
    past = [(date(2026, 12, 9), snap("a/x", "b/y", forks=20)), (date(2026, 12, 8), snap("b/y", "a/x", forks=5))]
    totals = history.weekly_totals(past)
    assert [(t["name"], t["forks_week"], t["days_top5"], t["best_rank"], t["stars"]) for t in totals] == [
        ("a/x", 24, 2, 1, 100),
        ("b/y", 24, 2, 1, 101),
    ]
