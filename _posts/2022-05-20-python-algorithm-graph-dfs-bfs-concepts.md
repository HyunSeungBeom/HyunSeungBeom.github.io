---
title: "[파이썬 알고리즘] 그래프(DFS, BFS) 개념"
date: 2022-05-20 15:56:21 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 42
---

**그래프 순회**

\- 그래프 순회란 그래프 탐색이라고도 불리며 그래프의 각 정점을 방문하는 과정

\- 그래프의 각 정점을 방문하는 그래프 순회(Graph Traversals)에는 크기 **깊이 우선 탐색(Depth-First Search)**과 **너비 우     선 탐색(Breadth-First Search)**의 2가지 알고리즘이 있다.

\- 일반적으로 많이 쓰는 것은 DFS이다.

**DFS VS BFS**

\- DFS는 주로 _스택_으로 구현하거나 재귀로 구현하며, 백트래킹을 통해 뛰어난 효용을 보임

\- BFS는 주로 _큐_로 구현하며, 그래프의 최단 경로를 구하는 문제 등에 사용된다.

**\* DFS(깊이 우선 탐색)**

\- 일반적으로 DFS는 스택으로 구현하며, 재귀를 이용하면 좀 더 간단하게 구현할 수 있다.

\- 코딩 테스트 시에는 _재귀 구현_이 더 선호된다.

**재귀 구조로 표현**

**\- 재귀 구조 파이썬 코드**

```python
def recursive_dfs(v, discovered=[]):
    discovered.append(v)
    for w in graph[v]:
        if w not in discovered:
            discovered = recursive_dfs(w, discovered)
    return discovered
```

이 DFS 코드는 수학의 공식 같은 것이니까 외워두면 좋을 것 같다.

**\- 스택을 이용한 반복 구조로 구현**

```python
def iterative_dfs(start_v):
    discovered = []
    stack = [start_v]
    while stack:
        v = stack.pop()
        if v not in discovered:
            discovered.append(v)
            for w in graph[v]:
                stack.append(w)
    return discovered
```

\- 재귀보다 빠르지만 코드가 길다.

\- 좀 더 직관적이라 이해하기 쉽다

**\* BFS(너비 우선 탐색)**

\- BFS는 DFS보다 쓰임새는 적지만, _최단 경로를 찾는 다익스트라 알고리즘_ 등에 매우 유용하게 쓰인다.

**\- 큐를 이용한 반복 구조로 구현**

```python
def iterative_bfs(start_v):
    discovered = [start_v]
    queue = [start_v]
    while queue:
        v = queue.pop(0)
        for w in graph[v]:
            if w not in discovered:
                discovered.append(w)
                queue.append(w)
    return discovered
```

**BFS를 재귀로 구현 불가**

**\- 큐로 구현해야 됨!**

**백트래킹(Backtracking)**

**백트래킹은 해결책에 대한 후보를 구축해 나아가다 가능성이 없다고 판단되는 즉시 후포를 포기(백트랙)해 정답을 찾아가는 범용적인 알고리즘으로 제약 충족 문제(Constraint Satisfaction Problems)에 특히 유용**

\- DFS를 이야기하다 보면 항상 백트래킹이라는 단어가 나온다.

\- 백트래킹은 DFS보다 좀 더 광의의 의미를 지닌다.

\- 백트래킹은 DFS와 같은 방식으로 탐색하는 모든 방법을 뜻하며, DFS는 백트래킹의 골격을 이루는 알고리즘이다.

\- 브루트 포스와 유사하지만 한번 방문 후 가능성이 없는 경우네는 즉시 후보를 포기한다는 점에서 매번 같은 경로를 방문하는 브루트 포스보다는 훨씬 더 효율적!

**제약 충족 문제**

**제약 충족 문제란 수많은 제약 조건(Constraints)을 충족하는 상태(States)를 찾아내는 수학 문제를 일컫는다.**

\- 백트래킹은 제약 충족 문제를 풀이하는 데 필수적인 알고리즘이다.

\- 제약 충족 문제는 대표적으로 스도쿠(Sudoku)처럼 1에서 9까지 숫자를 한 번만 넣는(제약 조건 충족) 정답을 찾아내는 모든 문제 유형을 말한다.

\- 스도쿠를 잘 풀이하려면 백트래킹을 하면서 가지치기를 통해 최적화하는 형태로 풀이할 수 있다.

\- 스도쿠 외에도 십자말 풀이, 8 퀸 문제, 4색 문제 같은 퍼즐 문제와 배낭 문제, 문자열 파싱, 조합 최적화 문제 등이 모두 제약 충족 문제애 속한다.
