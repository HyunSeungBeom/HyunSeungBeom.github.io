"""HTTP 요청 도우미. 시간 제한을 두고, 서버 오류는 잠깐 쉬었다가 다시 시도한다"""

import time

import requests

_session = requests.Session()
_session.headers["User-Agent"] = "SeungBeom.dev-daily-news (+https://hyunseungbeom.github.io)"


def get(url, headers=None, params=None, timeout=20, retries=2, stream=False):
    """GET 요청. 5xx와 연결 오류만 다시 시도하고, 나머지 응답은 그대로 돌려준다."""
    for attempt in range(retries + 1):
        try:
            res = _session.get(url, headers=headers, params=params, timeout=timeout, stream=stream)
            if res.status_code < 500:
                return res
            error = requests.HTTPError(f"{res.status_code} {url}")
        except requests.RequestException as e:
            error = e
        if attempt < retries:
            time.sleep(2 * (attempt + 1))
    raise error


def post(url, json, headers=None, timeout=90):
    """POST 요청. 다시 시도할지는 부르는 쪽이 정한다."""
    return _session.post(url, json=json, headers=headers, timeout=timeout)
