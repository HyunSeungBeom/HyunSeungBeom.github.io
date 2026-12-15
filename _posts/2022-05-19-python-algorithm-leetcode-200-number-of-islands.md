---
title: "[파이썬 알고리즘] 리트코드200 - 섬의개수(Number of Islands)"
date: 2022-05-19 18:24:39 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 40
---

[https://leetcode.com/problems/number-of-islands/](https://leetcode.com/problems/number-of-islands/) 

> [Number of Islands - LeetCode](https://leetcode.com/problems/number-of-islands/)  
> Level up your coding skills and quickly land a job. This is the best place to expand your knowledge and get prepared for your next interview.

![](/assets/img/tistory/40/1.webp){: w="432" h="711" }

**문제** 

**1을 육지로, 0을 물로 가정한 2D 그리드 맵이 주어졌을때, 섬의 개수를 계산해라(연결되어 있는 1의 덩어리 개수        를 구하라)**

**풀이 1) DFS로 그래프 탐색**

```python
from typing import List


def numIslands(self, grid: List[List[str]]) -> int:
    def dfs(i, j):
        # 더 이상 땅이 아닌 경우 종료
        if i < 0 or i >= len(grid) or \
                j < 0 or j >= len(grid[0]) or \
                grid[i][j] != '1':
            return

        grid[i][j] = 0

        # 동서남북 탐색
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)

    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                dfs(i, j)
                # 모든 육지 탐색 후 카운트 1 증가
                count += 1
    return count
```
