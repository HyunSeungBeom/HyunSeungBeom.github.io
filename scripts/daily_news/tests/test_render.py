from datetime import date, datetime

from scripts.daily_news import config, render

NOW = datetime(2026, 12, 10, 6, 31, tzinfo=config.KST)
SIGNALS = {"template": False, "deploy_button": False, "fork_hint": False, "contributing": True, "ratio": 0.12,
           "median_ratio": 0.1, "license": "MIT", "latest_release": "2026-12-08", "created": "2025-10-30"}


def repo(name, forks_24h, capped=False, description="Hindsight: Agent Memory That Learns"):
    return {"name": name, "description": description, "topics": [], "language": "Python", "stars": 68361,
            "forks": 8217, "forks_24h": forks_24h, "capped": capped, "stars_today": None, "created": "2025-10-30"}


def ctx(**overrides):
    base = {"now": NOW, "top": [repo("hindsightai/hindsight", 341), repo("magnitudedev/magnitude", 150)],
            "why": {}, "signals": {}, "why_n": 3, "geeknews": [], "hn": [], "lede": None, "models": [],
            "candidates": 120, "ai_count": 90, "prev_ranks": None, "streak": 1, "tagline": None,
            "leaders": [], "weekly_url": None}
    base.update(overrides)
    return base


def test_md_neutralizes_html_liquid_and_table_pipes():
    out = render.md("<script>alert(1)</script> {{ site.title }} {% raw %} a|b *x*")
    assert "<script>" not in out and "&lt;script&gt;" in out
    assert "{{" not in out and "{%" not in out
    assert "|" not in out
    assert "\\*x\\*" in out


def test_safe_url_allows_only_http_and_encodes_link_breakers():
    assert render.safe_url("javascript:alert(1)") is None
    assert render.safe_url("https://a.example/x (1)|y") == "https://a.example/x%20%281%29%7Cy"


def test_title_puts_the_tool_first_and_counts_streaks():
    assert render.daily_title(ctx(tagline="학습하는 AI 에이전트 메모리")) == \
        "hindsight, 학습하는 AI 에이전트 메모리 · 12/10 fork 1위"
    assert render.daily_title(ctx(tagline="학습하는 AI 에이전트 메모리", streak=3)) == "hindsight, 3일째 fork 1위 · 12/10"
    assert render.daily_title(ctx()) == "hindsight · 12/10 fork 1위"


def test_fallback_tagline_strips_the_repo_name_and_tags():
    assert render.fallback_tagline(repo("hindsightai/hindsight", 1)) == "Agent Memory That Learns"
    assert render.fallback_tagline(repo("o/x", 1, description="<b>Fast</b> 🌊 agent")) == "Fast agent"
    assert render.fallback_tagline(repo("o/x", 1, description="x" * 41)) is None


def test_cautions_come_from_signals():
    risky = dict(SIGNALS, license=None, latest_release=None, created="2026-11-30")
    assert render.cautions(risky, date(2026, 12, 10)) == [
        "라이선스가 표시되지 않아 가져다 쓰기 전에 확인이 필요합니다.",
        "만든 지 10일 된 새 저장소입니다.",
        "정식 릴리스가 아직 없습니다.",
    ]
    assert render.cautions(SIGNALS, date(2026, 12, 10)) == []


def test_post_with_summaries_history_and_links():
    post = render.render_post(ctx(
        why={"hindsightai/hindsight": {"what": "에이전트 기억 라이브러리입니다.", "why": "직접 고쳐 쓰려는 사람이 많습니다.",
                                       "try": "pip로 설치합니다.", "tagline": "학습하는 AI 에이전트 메모리"}},
        signals={"hindsightai/hindsight": dict(SIGNALS, license=None)},
        lede=["에이전트 도구가 강세입니다.", "보안 소식이 눈에 띕니다."],
        geeknews=[{"title": "제목 <b>", "url": "https://news.hada.io/topic?id=1", "summary": "요약입니다."}],
        hn=[{"title": "Title", "title_ko": "번역 제목", "url": "https://example.com/a",
             "discussion": "https://news.ycombinator.com/item?id=1", "points": 716, "comments": 320,
             "summary": "요약입니다."}],
        models=["openai/gpt-oss-120b (Groq)"],
        prev_ranks={"hindsightai/hindsight": 3},
        tagline="학습하는 AI 에이전트 메모리",
        leaders=[{"date": date(2026, 12, 9), "name": "pingdotgg/t3code", "forks_24h": 188, "capped": False,
                  "url": "/posts/dev-news-20261209/"}],
        weekly_url="/posts/weekly-20261207/",
    ))
    assert post.startswith('---\ntitle: "hindsight, 학습하는 AI 에이전트 메모리 · 12/10 fork 1위"')
    assert ('description: "12월 10일 하루 fork 증가 1위는 hindsightai/hindsight(+341)입니다. '
            '2위 AI 도구와 개발 기사 2개를 함께 정리했습니다."') in post
    assert '  alt: "hindsightai/hindsight 저장소 미리보기"' in post
    assert '| <span class="rank">1</span> | [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | +341 | 68,361 | Python | 3위 |' in post
    assert '| <span class="rank">2</span> | [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | +150 | 68,361 | Python | 새로 |' in post
    assert "| 새로 |\n{: .rank-table}\n" in post
    assert '<div class="repo-card" markdown="1">\n\n### 1. [hindsightai/hindsight]' in post
    assert "### GeekNews\n{: .source .geeknews}\n" in post and "### Hacker News\n{: .source .hn}\n" in post
    assert post.count("{: .articles}") == 2
    assert '<div class="data-note" markdown="1">\n\n#### 데이터 기준' in post
    assert "- **왜 fork하나**: 직접 고쳐 쓰려는 사람이 많습니다." in post
    assert "- **주의할 점**: 라이선스가 표시되지 않아 가져다 쓰기 전에 확인이 필요합니다." in post
    assert "[README](https://github.com/hindsightai/hindsight#readme)" in post
    assert "- [제목 &lt;b&gt;](https://news.hada.io/topic?id=1): 요약입니다." in post
    assert "(716점 · 댓글 320개 · [토론](https://news.ycombinator.com/item?id=1))" in post
    assert "- 12/9(수) t3code +188 · [그날 글](/posts/dev-news-20261209/)" in post
    assert "- [지난주 묶음 보기](/posts/weekly-20261207/)" in post
    assert "설명 문장은 openai/gpt-oss-120b (Groq)가 README와 기사 원문을 보고 썼습니다." in post
    assert "[만드는 방법](/posts/welcome/#how-dev-news-is-made)" in post


def test_post_without_model_or_history():
    post = render.render_post(ctx())
    assert "요약 모델을 쓰지 못해 저장소 설명과 지표만" in post
    assert "- **설명(원문)**: Hindsight: Agent Memory That Learns" in post
    assert "**왜 fork하나**" not in post
    assert "| 언어 |\n" in post  # 어제 기록이 없으면 '어제' 칸을 두지 않는다
    assert "## 지난 7일 1위" not in post
    assert "오늘은 기사를 읽지 못했습니다." in post


def test_capped_count_shows_plus():
    assert "| +1,000+ |" in render.render_post(ctx(top=[repo("a/b", 1000, capped=True)]))


def test_weekly_digest():
    post = render.render_weekly({
        "now": datetime(2026, 12, 14, 6, 31, tzinfo=config.KST),
        "start": date(2026, 12, 7), "end": date(2026, 12, 13), "days": 4,
        "totals": [{"name": "hindsightai/hindsight", "forks_week": 1200, "capped": False, "days_top5": 4,
                    "best_rank": 1, "stars": 70000}],
        "leaders": [{"date": date(2026, 12, 10), "name": "hindsightai/hindsight", "forks_24h": 345, "capped": False,
                     "url": "/posts/dev-news-20261210/"}],
    })
    assert 'title: "지난주 가장 많이 fork된 AI 도구 1개 · 12/7~12/13"' in post
    assert "<!-- 이번 주 한마디" in post and "\n-->\n" in post
    assert '| <span class="rank">1</span> | [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | +1,200 | 4일 | 70,000 |\n{: .rank-table}' in post
    assert '<div class="data-note" markdown="1">' in post
    assert "- 12/10(목) hindsight +345 · [그날 글](/posts/dev-news-20261210/)" in post
    assert "- 기간: 2026-12-07 ~ 2026-12-13, 기록이 있는 날 4일" in post
