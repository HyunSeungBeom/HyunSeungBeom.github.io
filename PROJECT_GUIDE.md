# SeungBeom.dev 프로젝트 가이드

## 1. 기술 스택

| 기술 | 용도 |
|------|------|
| Jekyll + Chirpy 테마 | 정적 사이트 생성 |
| GitHub Pages | 호스팅 |
| GitHub Actions | 매일 개발뉴스 생성과 배포 |
| GitHub API, GeekNews, Hacker News | 개발뉴스의 숫자와 기사 출처 |
| Groq API (gpt-oss), 예비 Gemini API | 개발뉴스 요약 문장 |
| Giscus | 댓글 시스템 |
| GoatCounter | 방문 통계 |

---

## 2. 폴더 구조

```
HyunSeungBeom.github.io/
├── _config.yml              # 사이트 전체 설정
├── _posts/                  # 블로그 게시물 (마크다운)
├── _tabs/                   # 상단 메뉴 (About, Archives 등)
├── _data/                   # 사이트 데이터 (언어, 공유버튼 등)
├── _includes/               # 재사용 HTML 조각
├── assets/                  # 이미지, CSS, JS
│   └── img/avatar.png       # 프로필 이미지
├── data/trends/             # 날마다 센 AI 저장소 fork 기록 (사이트에는 올라가지 않음)
├── scripts/daily_news/      # 개발뉴스 생성 코드와 테스트
└── .github/workflows/
    ├── pages-deploy.yml     # 사람이 push했을 때 빌드 & 배포
    └── daily-news.yml       # 매일 개발뉴스 생성 & 배포
```

---

## 3. 자동화 흐름

### 매일 개발뉴스 (오전 6시 17분 KST)

```
┌──────────────────────────────────────────────────────────────┐
│                  매일 오전 6시 17분 (KST)                     │
│        cron: '17 21 * * *' (UTC, 정각은 예약이 밀려서 피함)    │
└──────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────────┐
│            GitHub Actions: daily-news.yml                    │
├──────────────────────────────────────────────────────────────┤
│  0. 월요일이면 지난주 묶음 (data/trends 7일치, 3일 이상일 때)  │
│  1. 후보 저장소 모으기                                        │
│     ├─ GitHub 트렌딩 (daily, weekly)                         │
│     ├─ 최근 14일 순위권 (data/trends)                         │
│     └─ GitHub 검색 API (AI 토픽, 최근 생성)                   │
│  2. AI 저장소만 골라 지난 24시간 새 fork 수 세기              │
│  3. GeekNews, Hacker News 기사 모으기                        │
│  4. 요약 모델로 문장 쓰기 (실패하면 숫자와 링크만)            │
│  5. _posts/날짜-dev-news-날짜.md, data/trends/날짜.json       │
│  6. commit & push                                            │
│  7. Jekyll 빌드 → GitHub Pages 배포 (같은 job 안에서)         │
│  8. 실패하면 이슈 "개발뉴스 자동 글 실패"에 로그 링크          │
└──────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────────┐
│          https://hyunseungbeom.github.io 에 반영             │
└──────────────────────────────────────────────────────────────┘
```

- Actions의 `GITHUB_TOKEN`으로 한 push는 `pages-deploy.yml`을 깨우지 않는다. 그래서 `daily-news.yml`이 직접 빌드하고 배포한다.
- 요약 모델이 모두 실패해도 숫자 표와 기사 링크로 글을 올린다. 커밋이 끊기면 GitHub가 60일 뒤 예약 실행을 끈다(2026-10에 실제로 꺼졌다).
- GitHub fork 순위를 못 모은 날은 글을 올리지 않고 실패로 끝낸다. 기사만 옮겨 붙인 글은 검색엔진이 피드 재게시로 볼 수 있다.

### 글 형식 (2026-12-10 조사 반영)
- 제목은 도구 이름을 앞에 둔다: `hindsight, 학습하는 AI 에이전트 메모리 · 12/10 fork 1위`. 같은 도구가 연속 1위면 `hindsight, 2일째 fork 1위 · 12/11`.
- 날짜형 제목과 맨 앞 [말머리]는 쓰지 않는다. velog에서 날짜형 데일리 뉴스 글 211편의 조회 중앙값이 1회였다.
- 순위표의 '어제' 칸, '지난 7일 1위'와 그날 글 링크, 월요일 주간 묶음으로 지난 글을 잇는다.
- 월요일 주간 묶음의 '이번 주 한마디'는 직접 쓴다. GitHub 웹에서 그 글을 열어 주석 줄(`<!--`, `-->`)을 지우고 3줄을 쓴다.

---

## 4. 주요 설정 (_config.yml)

### 기본 설정
```yaml
title: SeungBeom.dev
tagline: "매일 성장하는 개발자의 기록"
url: "https://hyunseungbeom.github.io"
timezone: Asia/Seoul
lang: ko-KR
future: true  # 시간대 차이로 인한 게시물 누락 방지
```

### 댓글 (Giscus)
```yaml
comments:
  provider: giscus
  giscus:
    repo: HyunSeungBeom/HyunSeungBeom.github.io
    repo_id: R_kgDOQ63F_Q
    category: Announcements
    category_id: DIC_kwDOQ63F_c4C1hyO
    lang: ko
```

### 방문 통계 (GoatCounter)
```yaml
analytics:
  goatcounter:
    id: seungbeom
```

---

## 5. 개발뉴스 생성 코드

### 폴더: `scripts/daily_news/`

| 파일 | 역할 |
|------|------|
| `main.py` | 전체 순서, 오늘 글이 이미 있으면 건너뛰기, `--dry-run`·`--no-llm` |
| `collect_github.py` | 후보 모으기, 24시간 새 fork 수, '왜 fork할까' 신호(템플릿, 배포 버튼, 라이선스 등) |
| `collect_articles.py` | GeekNews 피드, Hacker News 첫 화면, 기사 본문 앞부분, 같은 소식 판별 |
| `history.py` | `data/trends` 기록으로 어제 순위, 연속 1위, 지난 7일 1위, 주간 합계 |
| `llm.py` | 요약 모델 고르기(제공자 모델 목록에서), 실패 시 다음 모델, 한국어 검사 |
| `writing.py` | 모델에 주는 지시문과 답 검사 |
| `render.py` | 마크다운 글 만들기, 외부 글 이스케이프(HTML, Liquid, 표 구분자) |
| `config.py` | 숫자와 목록 설정 |

### 원칙
- 숫자와 링크는 API 데이터에서 코드가 넣는다. 모델은 문장만 쓴다.
- 저장소 설명, README, 기사 제목, 모델이 쓴 문장은 모두 `render.md()`를 거친다.

---

## 6. 관리 포인트

| 작업 | 위치 |
|------|------|
| AI 도구로 볼 토픽·키워드 | `scripts/daily_news/config.py` → `AI_TOPICS`, `AI_KEYWORDS` |
| 요약 모델 선호 순서 | `scripts/daily_news/config.py` → `GROQ_MODELS` |
| 순위·기사 개수 | `scripts/daily_news/config.py` → `TOP_N`, `WHY_N`, `GEEKNEWS_N`, `HN_N` |
| 사이트 설정 변경 | `_config.yml` |
| 수동 게시물 작성 | `_posts/YYYY-MM-DD-제목.md` 파일 생성 |
| 워크플로우 수정 | `.github/workflows/` |
| 프로필 이미지 변경 | `assets/img/avatar.png` 교체 |
| 색·글꼴·카드·개발뉴스 표 스타일 | `assets/css/custom.css` (색은 맨 위 `--sb-*` 변수, 라이트·다크 따로) |
| 홈 첫 화면 소개 | `_includes/home-hero.html` (최신 개발뉴스 1위를 자동으로 보여 줌) |
| 사이드바 발행 표시·카테고리 바로가기 | `_includes/sidebar.html` |
| 홈 목록에서 숨길 글 | 머리말에 `hidden: true` (카테고리·태그에는 남음) |

### 테마를 덮어쓴 파일 (2026-12-10, Chirpy v7.6.0 기준)
- `_layouts/home.html`, `_includes/sidebar.html`, `_includes/update-list.html`, `_includes/trending-tags.html`는 테마 원본을 복사해 고쳤다. 고친 곳에는 "테마 원본(v7.6.0)에 더한 부분" 주석이 있다.
- `_includes/head.html`은 그 전부터 덮어쓰고 있었고, Pretendard 글꼴 줄을 더했다.
- Gemfile이 `~> 7.4`라 CI는 7.x 최신판을 받는다. 테마가 올라가면 이 파일들을 새 원본과 비교해 고친 곳만 옮긴다.

---

## 7. 외부 서비스 링크

| 서비스 | URL |
|--------|-----|
| 블로그 | https://hyunseungbeom.github.io |
| GitHub 저장소 | https://github.com/HyunSeungBeom/HyunSeungBeom.github.io |
| 방문 통계 | https://seungbeom.goatcounter.com |
| 댓글 관리 | https://github.com/HyunSeungBeom/HyunSeungBeom.github.io/discussions |
| GitHub Actions | https://github.com/HyunSeungBeom/HyunSeungBeom.github.io/actions |
| Groq 모델 은퇴 목록 | https://console.groq.com/docs/deprecations |

---

## 8. 로컬 개발 환경

### 의존성 설치
```bash
bundle install
pip install -r requirements.txt pytest
```

### 로컬 서버 실행
```bash
bundle exec jekyll serve
# http://127.0.0.1:4000 에서 확인
```

### 개발뉴스 테스트
```bash
python -m pytest scripts/daily_news/tests

# 실제 데이터로 글만 만들어 보기 (dry-run-output/ 에 쓴다, 커밋 안 함)
GITHUB_TOKEN="$(gh auth token)" python -m scripts.daily_news --dry-run --no-llm
```

---

## 9. 게시물 작성 형식

### 카테고리
| 카테고리 | 내용 |
|------|------|
| 개발뉴스 | 매일 자동으로 올라오는 AI 도구 fork 순위와 개발 기사, 월요일 주간 묶음 |
| 개발노트 | 직접 쓴 글 |
| CS 딥다이브 | 2026-01 ~ 2026-08에 AI로 만든 개념 글 67편 (더 만들지 않음, 검색 제외) |

- CS 딥다이브는 원래 209편이었지만 같은 주제가 같은 주소를 써서 142편이 덮여 보이지 않았다. 2026-12-10에 겹친 파일을 지우고 주소마다 사이트에 보이던 최신 판만 남겼다.
- 남은 67편은 머리말에 `sitemap: false`, `noindex: true`를 달아 검색에서 뺐다. `noindex`는 `_includes/metadata-hook.html`이 `<meta name="robots" content="noindex">`로 내보낸다. 손본 글은 두 줄을 지우면 다시 검색에 나온다.

### 파일명
```
YYYY-MM-DD-제목.md
예: 2026-01-28-react-fiber-architecture.md
개발뉴스: 2026-12-10-dev-news-20261210.md
주간 묶음: 2026-12-14-weekly-20261214.md
```
- 글 주소는 파일 이름에서 날짜를 뺀 부분이다(`/posts/:title/`). 개발뉴스는 날짜를 한 번 더 넣어야 날마다 주소가 다르다(`/posts/dev-news-20261210/`). 같은 이름을 쓰면 앞 글이 덮인다(옛 CS 딥다이브 142편이 그렇게 사라졌다).

### Front Matter
```yaml
---
title: "제목"
date: 2026-01-28 10:00:00 +0900
categories: [개발노트]
tags: [태그1, 태그2]
description: "홈 카드와 검색 결과에 보일 한 줄"
---
```

---

## 10. 트러블슈팅

### 게시물이 사이트에 안 보일 때
1. `_config.yml`에 `future: true` 확인
2. 파일명 날짜 형식 확인 (YYYY-MM-DD)
3. Front Matter의 date 형식 확인

### 개발뉴스가 안 올라올 때
1. 저장소 이슈 "개발뉴스 자동 글 실패"에 남은 로그 링크 확인
2. Actions 탭에서 `Daily Dev News`가 꺼져 있지 않은지 확인 (60일 동안 커밋이 없으면 GitHub가 끈다)
3. Actions 탭 → `Daily Dev News` → Run workflow로 다시 실행 (`dry_run`을 켜면 커밋 없이 결과만 artifact로 받는다)

### 요약 문장이 빠지고 숫자만 올라올 때
1. 로그의 "요약 모델 후보" 줄 확인. "없음"이면 Secrets의 `GROQ_API_KEY`, `GEMINI_API_KEY` 확인
2. Groq가 모델을 은퇴시켰으면 자동으로 다음 모델을 쓴다. 선호 순서는 `config.py`의 `GROQ_MODELS`에서 바꾼다

### 로그에 "트렌딩 페이지 구조가 바뀐 것 같습니다"가 나올 때
- 비공식 HTML이라 바뀔 수 있다. 검색 API로 계속 돌지만, `collect_github.parse_trending()`을 새 HTML에 맞게 고친다
