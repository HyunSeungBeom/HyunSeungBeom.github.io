"""수집한 데이터와 요약으로 개발뉴스 마크다운을 만든다

숫자와 링크는 모두 여기서 데이터로 넣는다. 요약 모델이 쓴 문장과 저장소 설명, 기사 제목은
외부 글이라 md()를 거쳐 HTML·Liquid·마크다운 문법이 효과를 내지 못하게 한다.
"""

import html
import json
import re
from datetime import date
from urllib.parse import quote

HOW_URL = "/posts/welcome/#how-dev-news-is-made"
RANK = '<span class="rank">{}</span>'  # 순위 배지(custom.css .rank-table)
WEEKDAYS = "월화수목금토일"
MD_SPECIALS = re.compile(r"([\\`*_\[\]])")
NOT_IN_TITLE = re.compile("[<>\"`\\[\\]{}|\U0001F000-\U0001FFFF☀-➿]")


def md(text):
    """외부 글을 본문에 글자 그대로 보이게 넣는다.

    HTML 태그(<script> 등), Liquid 문법({{ }}, {% %}), 표 구분자(|), 마크다운 기호를 바꾼다.
    """
    text = re.sub(r"\s+", " ", str(text)).strip()
    text = html.escape(text, quote=False)
    text = text.replace("{", "&#123;").replace("}", "&#125;").replace("|", "&#124;")
    return MD_SPECIALS.sub(r"\\\1", text)


def title_text(text):
    """제목에 넣을 외부 글. 테마가 제목을 이스케이프하지 않고 내보내므로 태그·괄호·이모지를 뺀다."""
    text = re.sub(r"<[^>]*>", "", str(text))
    return re.sub(r"\s+", " ", NOT_IN_TITLE.sub("", text)).strip()


def safe_url(url):
    """http(s) 주소만 쓰고, 마크다운 링크를 깨는 글자(괄호, 공백, | 등)는 인코딩한다."""
    url = (url or "").strip()
    if not re.match(r"https?://", url, re.IGNORECASE):
        return None
    return quote(url, safe=":/?#=&%+@~.,;!-_*'$")


def link(text, url):
    target = safe_url(url)
    return f"[{md(text)}]({target})" if target else md(text)


def short(name):
    return name.split("/", 1)[-1]


def fork_count(repo, key="forks_24h"):
    return f"+{repo[key]:,}" + ("+" if repo["capped"] else "")


def day_label(day):
    return f"{day.month}/{day.day}({WEEKDAYS[day.weekday()]})"


def fallback_tagline(repo):
    """요약 모델이 이름표를 못 쓴 날: GitHub 설명이 짧으면 그대로 쓴다('Name: ' 머리는 뗀다)."""
    text = re.sub(rf"^{re.escape(short(repo['name']))}\s*[:\-–]\s*", "", repo["description"] or "", flags=re.I)
    text = title_text(text)
    return text if 0 < len(text) <= 40 else None


def cautions(signals, today):
    """지표로 정하는 주의할 점. 요약 모델에 맡기지 않는다."""
    notes = []
    if not signals["license"]:
        notes.append("라이선스가 표시되지 않아 가져다 쓰기 전에 확인이 필요합니다.")
    if signals["created"]:
        age = (today - date.fromisoformat(signals["created"])).days
        if age < 30:
            notes.append(f"만든 지 {age}일 된 새 저장소입니다.")
    if not signals["latest_release"]:
        notes.append("정식 릴리스가 아직 없습니다.")
    return notes


def signal_text(signals):
    parts = []
    if signals["ratio"] is not None:
        parts.append(f"fork/star {signals['ratio']}(오늘 AI 후보 중앙값 {signals['median_ratio']})")
    parts.append(f"라이선스 {signals['license'] or '확인 안 됨'}")
    if signals["latest_release"]:
        parts.append(f"최근 릴리스 {signals['latest_release']}")
    parts.append(f"만든 날 {signals['created']}")
    flags = [("template", "템플릿 저장소"), ("deploy_button", "README에 배포 버튼"),
             ("fork_hint", "README에 fork 안내"), ("contributing", "기여 안내 있음")]
    parts += [label for key, label in flags if signals[key]]
    return " · ".join(parts)


def front_matter(now, title, description, tags, image=None):
    lines = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"date: {now:%Y-%m-%d %H:%M:%S} +0900",
        "categories: [개발뉴스]",
        f"tags: [{', '.join(tags)}]",
        f"description: {json.dumps(description, ensure_ascii=False)}",
    ]
    if image:
        lines += [
            "image:",
            f"  path: https://opengraph.githubassets.com/1/{image}",
            f"  alt: {json.dumps(image + ' 저장소 미리보기', ensure_ascii=False)}",
        ]
    return lines + ["---", ""]


def daily_title(ctx):
    leader, now = ctx["top"][0], ctx["now"]
    name, day = title_text(short(leader["name"])), f"{now.month}/{now.day}"
    if ctx["streak"] > 1:
        return f"{name}, {ctx['streak']}일째 fork 1위 · {day}"
    if ctx["tagline"]:
        return f"{name}, {title_text(ctx['tagline'])} · {day} fork 1위"
    return f"{name} · {day} fork 1위"


def daily_description(ctx):
    top, now = ctx["top"], ctx["now"]
    parts = []
    if len(top) > 1:
        parts.append(f"{'2' if len(top) == 2 else f'2~{len(top)}'}위 AI 도구")
    article_count = len(ctx["geeknews"]) + len(ctx["hn"])
    if article_count:
        parts.append(f"개발 기사 {article_count}개")
    tail = f" {'와 '.join(parts)}를 함께 정리했습니다." if parts else ""
    return f"{now.month}월 {now.day}일 하루 fork 증가 1위는 {top[0]['name']}({fork_count(top[0])})입니다.{tail}"


def lede(ctx):
    leader = ctx["top"][0]
    first = f"오늘 fork 1위는 {md(short(leader['name']))}({fork_count(leader)})입니다."
    if ctx["streak"] > 1:
        first += f" {ctx['streak']}일째 1위입니다."
    lines = [first] + [md(line) for line in (ctx["lede"] or [])]
    return ["> **한눈에 보기**", ">"] + [f"> - {line}" for line in lines] + ["{: .prompt-info }", ""]


def ranking(ctx):
    prev = ctx["prev_ranks"]
    rows = [
        "## 오늘 많이 fork된 AI 도구",
        "",
        "| 순위 | 저장소 | 24시간 새 fork | 전체 star | 언어 |" + (" 어제 |" if prev is not None else ""),
        "|:---:|:---|---:|---:|:---|" + (":---:|" if prev is not None else ""),
    ]
    for i, repo in enumerate(ctx["top"], 1):
        row = (f"| {RANK.format(i)} | {link(repo['name'], 'https://github.com/' + repo['name'])} | {fork_count(repo)} "
               f"| {repo['stars']:,} | {md(repo['language'] or '-')} |")
        if prev is not None:
            rank = prev.get(repo["name"].lower())
            row += f" {f'{rank}위' if rank else '새로'} |"
        rows.append(row)
    return rows + ["{: .rank-table}", ""]


def why_section(ctx):
    lines = ["## 왜 fork할까", ""]
    if not ctx["models"]:
        lines += ["> 오늘은 요약 모델을 쓰지 못해 저장소 설명과 지표만 싣습니다.", "{: .prompt-warning }", ""]
    for i, repo in enumerate(ctx["top"][: ctx["why_n"]], 1):
        url = f"https://github.com/{repo['name']}"
        lines += ['<div class="repo-card" markdown="1">', "", f"### {i}. {link(repo['name'], url)}", ""]
        why = ctx["why"].get(repo["name"])
        if why:
            lines += [f"- **무엇인가**: {md(why['what'])}",
                      f"- **왜 fork하나**: {md(why['why'])}",
                      f"- **써 보려면**: {md(why['try'])}"]
        else:
            lines.append(f"- **설명(원문)**: {md(repo['description'] or '설명이 없습니다.')}")
        signals = ctx["signals"].get(repo["name"])
        if signals:
            notes = cautions(signals, ctx["now"].date())
            if notes:
                lines.append(f"- **주의할 점**: {' '.join(notes)}")
            lines += ["", f"지표: {signal_text(signals)} · {link('README', url + '#readme')}"]
        lines += ["", "</div>", ""]
    return lines


def articles(ctx):
    lines = ["## 오늘의 개발 기사", ""]
    if not ctx["geeknews"] and not ctx["hn"]:
        return lines + ["> 오늘은 기사를 읽지 못했습니다.", "{: .prompt-warning }", ""]
    # 제목 아래·목록 아래의 {: ...}는 kramdown이 그 블록에 붙이는 클래스(custom.css의 출처 꼬리표)
    if ctx["geeknews"]:
        lines += ["### GeekNews", "{: .source .geeknews}", ""]
        for it in ctx["geeknews"]:
            summary = f": {md(it['summary'])}" if it.get("summary") else ""
            lines.append(f"- {link(it['title'], it['url'])}{summary}")
        lines += ["{: .articles}", ""]
    if ctx["hn"]:
        lines += ["### Hacker News", "{: .source .hn}", ""]
        for it in ctx["hn"]:
            summary = f": {md(it['summary'])}" if it.get("summary") else ""
            meta = f"{it['points']:,}점 · 댓글 {it['comments']:,}개 · {link('토론', it['discussion'])}"
            lines.append(f"- {link(it.get('title_ko') or it['title'], it['url'])}{summary} ({meta})")
        lines += ["{: .articles}", ""]
    return lines


def leaders(ctx):
    """지난 며칠의 1위와 그날 글, 최근 주간 묶음. 내부 링크로 지난 글을 잇는다."""
    if not ctx["leaders"] and not ctx["weekly_url"]:
        return []
    lines = ["## 지난 7일 1위", ""]
    for leader in ctx["leaders"]:
        text = f"{day_label(leader['date'])} {md(short(leader['name']))} {fork_count(leader)}"
        lines.append(f"- {text}" + (f" · [그날 글]({leader['url']})" if leader["url"] else ""))
    if ctx["weekly_url"]:
        lines.append(f"- [지난주 묶음 보기]({ctx['weekly_url']})")
    return lines + [""]


def footer(ctx):
    if ctx["models"]:
        how = f"설명 문장은 {', '.join(ctx['models'])}가 README와 기사 원문을 보고 썼습니다."
    else:
        how = "오늘은 요약 모델을 쓰지 못해 설명 문장 없이 숫자와 링크만 실었습니다."
    return [
        '<div class="data-note" markdown="1">',
        "",
        "#### 데이터 기준",
        "",
        "- 이 글은 매일 아침 GitHub Actions가 자동으로 만듭니다. 숫자와 링크는 GitHub, GeekNews, "
        f"Hacker News에서 그대로 가져왔고, {how} 틀린 곳은 댓글로 알려 주세요. [만드는 방법]({HOW_URL})",
        f"- 수집 시각: {ctx['now']:%Y-%m-%d %H:%M} KST",
        "- 24시간 새 fork: 지금 남아 있는 공개 fork 가운데 수집 시각 전 24시간 안에 만들어진 수입니다. "
        "저장소마다 1,000개까지 세고, 넘으면 1,000+로 적습니다.",
        f"- 후보: GitHub 트렌딩과 검색에서 모은 저장소 {ctx['candidates']}개 가운데 "
        f"AI 도구 {ctx['ai_count']}개의 fork를 셌습니다.",
        "",
        "</div>",
        "",
    ]


def render_post(ctx):
    """ctx 키: now, top, why, signals, why_n, geeknews, hn, lede, models, candidates, ai_count,
    prev_ranks, streak, tagline, leaders, weekly_url"""
    lines = front_matter(ctx["now"], daily_title(ctx), daily_description(ctx), ["AI", "GitHub", "fork"],
                         image=ctx["top"][0]["name"])
    lines += lede(ctx) + ranking(ctx) + why_section(ctx) + articles(ctx) + leaders(ctx) + footer(ctx)
    return "\n".join(lines)


def render_weekly(ctx):
    """ctx 키: now, start, end, totals(상위 10), days(기록 있는 날 수), leaders(날짜순)"""
    start, end, totals = ctx["start"], ctx["end"], ctx["totals"]
    leader = totals[0]
    period = f"{start.month}/{start.day}~{end.month}/{end.day}"
    title = f"지난주 가장 많이 fork된 AI 도구 {len(totals)}개 · {period}"
    description = (f"{period} 주간 1위는 {leader['name']}({fork_count(leader, 'forks_week')})입니다. "
                   "날마다 센 24시간 새 fork를 더해 순위를 냈습니다.")
    lines = front_matter(ctx["now"], title, description, ["AI", "GitHub", "fork", "주간"], image=leader["name"])
    # '이번 주 한마디'는 운영자가 직접 쓴다. 쓰기 전에는 주석이라 화면에 보이지 않는다
    lines += [
        "<!-- 이번 주 한마디: 맨 위와 맨 아래의 주석 줄을 지우고, 아래 칸에 3줄을 직접 쓰세요.",
        "> **이번 주 한마디**",
        ">",
        "> - ",
        "{: .prompt-tip }",
        "-->",
        "",
        "## 지난주 fork 순위",
        "",
        "| 순위 | 저장소 | 7일 새 fork | Top 5에 든 날 | 전체 star |",
        "|:---:|:---|---:|:---:|---:|",
    ]
    for i, repo in enumerate(totals, 1):
        lines.append(f"| {RANK.format(i)} | {link(repo['name'], 'https://github.com/' + repo['name'])} "
                     f"| {fork_count(repo, 'forks_week')} | {repo['days_top5']}일 | {repo['stars']:,} |")
    lines += ["{: .rank-table}", "", "## 날마다 1위", ""]
    for day in ctx["leaders"]:
        text = f"{day_label(day['date'])} {md(short(day['name']))} {fork_count(day)}"
        lines.append(f"- {text}" + (f" · [그날 글]({day['url']})" if day["url"] else ""))
    lines += [
        "",
        '<div class="data-note" markdown="1">',
        "",
        "#### 데이터 기준",
        "",
        f"- 기간: {start} ~ {end}, 기록이 있는 날 {ctx['days']}일",
        "- 7일 새 fork: 날마다 센 '24시간 새 fork'를 더한 값입니다. 실행 시각이 날마다 조금씩 달라 "
        "실제 7일 합과 조금 다를 수 있습니다.",
        f"- 이 글은 매일 남긴 기록으로 자동으로 만들고, '이번 주 한마디'만 직접 씁니다. [만드는 방법]({HOW_URL})",
        "",
        "</div>",
        "",
    ]
    return "\n".join(lines)
