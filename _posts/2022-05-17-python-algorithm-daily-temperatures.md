---
title: "[파이썬 알고리즘] 일일 온도"
date: 2022-05-17 01:07:30 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 26
---

![](/assets/img/tistory/26/1.webp){: w="487" h="589" }

**\- 내가 생각하는 출제의도**

스택을 써야하는 것 같은데 ... 스택을 처음쓰려니까 구현이 안된다.

그래서 책에 있는 풀이를 한줄 한줄 주석처리하며 이해를 해보겠다.

**\- 풀이를 보면서 알게 된 내용**

1)enumerate()는 '열거하다'는 뜻의 함수로, 여러 가지 자료형(list, set,tuple 등)을 인덱스를 포함한 enumerate 객체로 리턴한다. 사용 방법은 다음과 같다.

\>>>a = \[1,2,3,2,45,2,5\]

\>>>a

\[1,2,3,2,45,2,5\]

\>>>enumerate(a)

\<enumrate object at 0x1010f8310>

\>>> list(enumerate(a))

\[(0, 1), (1, 2), (2, 3), (3, 2), (4, 45), (5, 2), (6, 5)\]

**enumertae를 사용해서 a =\['a1', 'b2', 'c3'\]를 출력 해보자**

**\- 내가 아는 기본적인 구조**

```python
for i in rage(len(a)):

    print(i, a[i])
```

**\- range를 사용하지 않고 쓰는 구조**

```python
i = 0
for v in a:
    print(i, v)
    i += 1
```

**\-enumerate()를 활용**

```python
for i, v in enumerate(a):
    print(i, v)
```

**\- 전체 코드**

```python
from typing import List

def dailyTemperatures(self, T: List[int]) -> List[int]:
    answer = [0] * len(T)
    # answer 값을 입력준 T만큼 [0,0,0,0, ...] 만들겠어
    stack = []
    # 스택을 쓸거야. 리스트 형식으로
    for i, cur in enumerate(T):
        while stack and cur > T[stack[-1]]:
            # 현재 온도가 스택 값보다 높다면
            last = stack.pop()
            # 마지막 값을 pop
            answer[last] = i - last

        stack.append(i)

    return answer
```
