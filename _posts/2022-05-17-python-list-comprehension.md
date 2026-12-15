---
title: "[파이썬 문법] 리스트 컴프리헨션"
date: 2022-05-17 11:56:08 +0900
categories: ["문법", "파이썬"]
tags: []
tistory_id: 28
---

**리스트 컴프리헨션**

**\- 기존 리스트를 기반으로 새로운 리스트를 만들어내는 구문**

**홀수인 경우 리스트 컴프리헨션**

**\>>> \[n \* 2 for n in range(1, 10 + 1) if n % 2 == 1\]  
\[2, 6, 10, 14, 18\]**

**리스트 컴프리헨션을 쓰지 않을 경우**

```python
a = []
for n in range(1, 10 + 1):
    if n % 2 == 1:
        a.append(n * 2)

print(a)
```

**\[2, 6, 10, 14, 18\]**

\- 코드가 훨씬 더 길어짐, 별도의 리스트 변수 또한 필요해졌다.

**리스트 컴프리헨션은 버전 2.7 이후에는 리스트 외에도 딕셔너리 등이 가능하도록 추가됐다.**

```python
a = {}
for key, value in original.items():
    a[key] = value
```

a = { key: value for key, value in original.items()}
