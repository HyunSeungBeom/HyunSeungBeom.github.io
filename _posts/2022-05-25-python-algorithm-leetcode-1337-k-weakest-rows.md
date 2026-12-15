---
title: "[파이썬 알고리즘] 1337. leetcode- The K Weakest Rows in a Matrix"
date: 2022-05-25 15:56:11 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 58
---

![](/assets/img/tistory/58/1.webp){: w="396" h="735" }

![](/assets/img/tistory/58/2.webp){: w="395" h="512" }

문제 설명 

1은 군인, 0은 민간인이다. 각 열에서 제일 군인이 적은 열을 찾고 k 만큼 반환해라

```python
import heapq
from typing import List


class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        power = []
        for r, row in enumerate(mat):
            tmp = 0
            for n in row:
                if n:
                    tmp += 1
                else:
                    break
            power.append((tmp, r))
        heapq.heapify(power)
        return [heapq.heappop(power)[1] for _ in range(k)]
```
