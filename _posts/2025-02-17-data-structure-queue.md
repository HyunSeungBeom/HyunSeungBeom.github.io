---
title: "큐(Queue)"
date: 2025-02-17 19:11:28 +0900
categories: ["자료구조"]
tags: ["javasript", "Queue", "자바스크립트", "큐"]
tistory_id: 135
---

### 큐(Queue)란?

-   큐는 **FIFO(First In First Out)** 방식으로 데이터를 처리하는 자료구조입니다.
-   데이터가 들어가는 순서대로 처리되는 특성을 가집니다.
-   일반적인 작업 처리 순서나 요청을 순차적으로 처리하는 시스템에서 자주 사용됩니다.

| 비교항목 | 큐(Queue) |
| --- | --- |
| 메모리 구조 | 선형 구조 (배열 또는 연결 리스트 기반) |
| 접근 속도 | O(1) (양 끝에서만 접근 가능) |
| 삽입/삭제 속도 | O(1) (앞에서 삭제, 뒤에서 삽입) |
| 메모리 사용량 | 데이터를 저장 |
| 정렬 | 기본 제공되지 않음 |

### 큐(Queue)의 주요 연산

-   enqueue: 큐에 데이터를 추가하는 연산
-   dequeue: 큐에서 데이터를 제거하고 반환하는 연산
-   peek: 큐에서 가장 앞에 있는 데이터를 반환 (제거하지 않음)
-   isEmpty: 큐가 비어있는지 확인하는 연산
-   size: 큐에 들어있는 데이터의 개수를 반환하는 연산

```javascript
class Queue {
    constructor() {
        this.items = [];
    }

    // 큐에 값 삽입 (O(1))
    enqueue(item) {
        this.items.push(item);
    }

    // 큐에서 값 삭제 (O(1))
    dequeue() {
        return this.items.shift();
    }

    // 큐의 첫 번째 값 확인 (O(1))
    peek() {
        return this.items[0];
    }

    // 큐가 비어있는지 확인 (O(1))
    isEmpty() {
        return this.items.length === 0;
    }

    // 큐의 크기 확인 (O(1))
    size() {
        return this.items.length;
    }
}

// 큐 사용 예제
const queue = new Queue();
queue.enqueue(10);
queue.enqueue(20);
queue.enqueue(30);
console.log(queue.peek());  // 10
console.log(queue.dequeue());  // 10
console.log(queue.size());  // 2
```

### 🔹 큐를 활용한 코딩 테스트 예제 

\- **두 큐의 합을 구하기**

```javascript
function sumOfTwoQueues(queue1, queue2) {
    let sum = 0;
    while (queue1.length > 0 && queue2.length > 0) {
        sum += queue1.shift();  // 큐1에서 앞의 값 꺼내기
        sum += queue2.shift();  // 큐2에서 앞의 값 꺼내기
    }
    return sum;
}

// 예제 큐
const queue1 = [1, 2, 3];
const queue2 = [4, 5, 6];

const result = sumOfTwoQueues(queue1, queue2);
console.log(result);  // 21
```

**\- 미로 찾기(Breadth-First Search, BFS)**

시작 지점에서 미로를 탈출하기 위한 경로를 찾기

```javascript
function bfs(grid, start) {
  const queue = [start]; // 큐는 배열로 구현
  const visited = new Set();
  visited.add(JSON.stringify(start)); // 좌표를 문자열로 저장

  // 방향 설정 (오른쪽, 아래, 왼쪽, 위)
  const directions = [
    [0, 1],
    [1, 0],
    [0, -1],
    [-1, 0],
  ];

  while (queue.length > 0) {
    const [x, y] = queue.shift(); // 큐에서 첫 번째 요소를 꺼냄

    // 방문한 곳이 목표라면 리턴
    if (grid[x][y] === "G") {
      return true;
    }

    // 주변 노드 확인
    for (let [dx, dy] of directions) {
      const newX = x + dx,
        newY = y + dy;

      // 경계 내에 있고, 벽이 아닌 곳을 방문
      if (
        grid[newX] &&
        grid[newX][newY] !== undefined &&
        grid[newX][newY] !== 1 &&
        !visited.has(JSON.stringify([newX, newY]))
      ) {
        queue.push([newX, newY]); // 큐에 새로운 좌표 추가
        visited.add(JSON.stringify([newX, newY])); // 방문한 좌표 추가
      }
    }
  }
  return false;
}

// 미로 그리기 (0은 빈 칸, 'G'는 목표 지점, 1은 벽)
const grid = [
  [0, 0, 0, 0],
  [0, "G", 0, 0],
  [0, 0, 0, 0],
  [0, 0, 0, 0],
];

const grid2 = [
  ["S", 0, 0, 0, 0],
  [1, 1, 0, 1, 0],
  [0, 1, 0, 1, 1],
  [0, 1, 1, 0, 0],
  [0, 1, 0, "G", 0],
];

const start = [0, 0];
console.log(bfs(grid, start)); // true
console.log(bfs(grid2, start)); // false
```

**\- 슬라이딩 윈도우 (최대값 구하기)**

```javascript
function maxSlidingWindow(nums, k) {
    const queue = [];  // 큐를 배열로 구현
    const result = [];

    for (let i = 0; i < nums.length; i++) {
        // 큐에서 범위를 벗어난 값 제거
        while (queue.length > 0 && queue[0] < i - k + 1) {
            queue.shift();  // 배열에서 첫 번째 값을 제거
        }
        // 큐에 새 값 추가
        while (queue.length > 0 && nums[queue[queue.length - 1]] < nums[i]) {
            queue.pop();  // 배열에서 마지막 값을 제거
        }
        queue.push(i);  // 현재 인덱스를 큐에 추가

        // 슬라이딩 윈도우가 k 크기 이상일 때 최대값을 결과에 추가
        if (i >= k - 1) {
            result.push(nums[queue[0]]);  // 큐의 첫 번째 값은 현재 윈도우의 최대값
        }
    }

    return result;
}

console.log(maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3));  // [3, 3, 5, 5, 6, 7]
```

### 큐의 활용 패턴 정리

| 문제 유형 | 큐(Queue) 활용 |
| --- | --- |
| **첫 번째 값을 빠르게 확인하고 처리** | 첫 번째 값을 빠르게 처리하고, 뒤쪽에서 값을 추가하는 방식이 유리 |
| **넓이 우선 탐색(BFS)** | 그래프 탐색에서 BFS를 구현할 때 필수적 |
| **순차적인 요청 처리** | 요청을 순차적으로 처리할 때 유리 (예: 작업 큐, 버퍼) |
| **슬라이딩 윈도우 문제** | 고정 크기의 구간을 다루는 문제에서 큐 사용 |
| **시간 제한이 중요한 문제** | 큐는 선입선출 방식으로, 이전에 처리된 작업이 먼저 처리되기 때문에 효율적 |
