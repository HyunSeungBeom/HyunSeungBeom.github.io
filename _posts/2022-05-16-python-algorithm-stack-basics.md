---
title: "[파이썬 알고리즘] 스택 구현 기초"
date: 2022-05-16 12:40:48 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 24
---

이것도 가장 기초중에 기초 무조건 알아야하는 내용이다.

파이썬에선 stack =\[\] 

이 리스트를 stack으로 써도 된다. 하지만

스택을 더 공부하기 위해

파이썬으로 스택을 구현해보았다.

```python
class Node:
    def __init__(self, item, next):
        self.item = item
        self.next = next

class stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, val):
        self.top = Node(val, self.top)

    def pop(self):
        if self.top is None:
            return None

        node = self.top
        self.top = self.top.next

        return node.item
```

이 과정이 그냥 흰 종이에 다 써내려갈 수 있어야 한다. 기초 of 기초니까
