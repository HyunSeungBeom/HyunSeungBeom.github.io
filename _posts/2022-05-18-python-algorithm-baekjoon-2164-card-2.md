---
title: "[파이썬 알고리즘] 백준_2164 - 카드 2"
date: 2022-05-18 00:27:14 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 33
---

![](/assets/img/tistory/33/1.webp){: w="1184" h="300" }

이 문제는 직접 구현했다.

직접 구현하니까 기분은 좋네요.

deque만 알면 쉬운 문제였던 것 같다.

deque 를 쓰면 시간복잡도도 많이 감소하니까 deque는 진짜 좋은 메소드인거 같다.

여기서 list를 쓰고 했으면 시간복잡도가 증가해서 좋은 코드가 되진 않을 것 같다.

```python
from collections import deque

N = int(input())
deque = deque(range(1, N + 1))

while (len(deque) > 1):
    deque.popleft()
    #맨 왼쪽값 삭제
    move_num = deque.popleft()
    deque.append(move_num)
    # move_num 뒤로 append 해주기

print(deque[0])
```
