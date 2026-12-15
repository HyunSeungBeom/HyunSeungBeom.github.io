---
title: "너비 우선 탐색 BFS(Breadth First Search)"
date: 2025-04-10 17:53:53 +0900
categories: ["알고리즘"]
tags: ["BFS", "javascript", "너비우선탐색", "알고리즘"]
tistory_id: 143
---

### 너비 우선 탐색(Breadth First Search)란?

-   트리나 그래프를 탐색하는 기법 중 하나로, 루트 노드(혹은 다른 임의의 노드)에서 시작해서 인접한 노드를 먼저 탐색하는 방법으로 깊게 탐색하기 전에 넓게 탐색하는 것이다.
-   두 노드 사이의 최단 경로 혹은 임의의 경로를 찾고 싶을 때 사용한다.
-   미로 찾기 등 최단 거리를 구해야 할 경우 사용된다.

![](/assets/img/tistory/143/1.webp){: w="329" h="333" }

1.  루트에서 시작한다 -> 큐: 1
2.  자식 노드들은 \[1\]에 저장한다. -> 큐: 2 3 4
3.  \[1\]에 저장된 노드들을 차례로 방문한다. 또한 각각의 자식들을 \[2\]에 저장한다. -> 큐: 3 4 5
4.  \[2\]에 저장된 노드들을 차례로 방문한다. 또한 각각의 자식들을 \[3\]에 저장한다. -> 큐: 4 5 6 7
5.  위의 과정을 반복한다.
6.  모든 노드를 방문하여 탐색을 마친다.

### JavaScript로 구현한 BFS

```javascript
function bfs(graph, start) {
  const visited = new Set(); // 방문한 노드를 저장
  const queue = [start]; // 큐 초기값으로 시작 노드

  while (queue.length > 0) {
    const node = queue.shift(); // 큐에서 꺼냄

    if (!visited.has(node)) {
      console.log(node); // 노드 방문
      visited.add(node); // 방문 표시

      // 이웃 노드를 큐에 추가
      for (const neighbor of graph[node]) {
        if (!visited.has(neighbor)) {
          queue.push(neighbor);
        }
      }
    }
  }
}

// 그래프 (인접 리스트)
const graph = {
  A: ['B', 'C'],
  B: ['A', 'D', 'E'],
  C: ['A', 'F'],
  D: ['B'],
  E: ['B'],
  F: ['C']
};

// 시작 노드 'A'로 BFS 실행
bfs(graph, 'A');
```

출력결과

```javascript
A
B
C
D
E
F
```

### BFS 정리

장점

1.  최단 경로를 보장하며, 트리의 레벨 순으로 탐색이 가능
2.  구현이 비교적 간단하며, 이해하기 쉽다
3.  모든 노드를 방문 할 수 있다

단점

1.  큐 사용으로 인해 많은 정점이 저장되면 메모리를 많이 소모할 수 있다.
2.  그래프가 넓거나 간선이 많은 경우 비효율적일 수 있다.

### 코딩 테스트 예제

백준 미로탐색

[https://www.acmicpc.net/problem/2178](https://www.acmicpc.net/problem/2178)

풀이

```javascript
function bfs(x, y) {
  const queue = [[x, y]];
  const result = [];
  const visisted = {};
  visisted[[x, y]] = 1;
  let dx = [0, 0, -1, 1];
  let dy = [-1, 1, 0, 0];
  while (queue.length) {
    for (let i = 0; i < queue.length; i++) {
      let now = queue.shift();
      result.push(now);
      for (let j = 0; j < 4; j++) {
        let nx = now[0] + dx[j];
        let ny = now[1] + dy[j];

        if (
          nx >= 0 &&
          ny >= 0 &&
          nx < N &&
          ny < M &&
          !visisted[[nx, ny]] &&
          map[nx][ny] === 1
        ) {
          visisted[[nx, ny]] = visisted[now] + 1;
          queue.push([nx, ny]);
        }
      }
    }
  }
  return visisted[[N - 1, M - 1]];
}
```

bfs 이미지 출처 

[https://namu.wiki/w/%EB%84%88%EB%B9%84%20%EC%9A%B0%EC%84%A0%20%ED%83%90%EC%83%89](https://namu.wiki/w/%EB%84%88%EB%B9%84%20%EC%9A%B0%EC%84%A0%20%ED%83%90%EC%83%89)
