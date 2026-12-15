---
title: "[파이썬 알고리즘] 스택을 이용한 큐 구현"
date: 2022-05-17 17:30:33 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 32
---

**문제:**

**\- push(x) : 요소 x를 큐 마지막에 삽입한다.**

**\- pop() : 큐 처음에 있는 요소를 제거한다.**

**\- peek() : 큐 처음에 있는 요소를 조회한다.**

**\- empty() :큐가 비어 있는지 여부를 리턴한다.**

**MyQueue queue = new MyQueue();**

**queue.push(1);**

**queue.push(2);**

**queue.push();  // 1 리턴**

**queue.pop();  // 1 리턴**

**queue.empty(0; // false 리턴**

**문제 그대로 스택을 이용해서 큐를 만드는 문제**

**생각해본 것** 

**1) 스택 FIFO, 큐 LIFO** 

**2) push할때 값을 역순으로 배치를 해보자. -> 도저히 안풀려서 책을 보니 스택하나로는 문제풀이 x 무한반복**

**문제풀이) 스택 2개 사용**

```python
class MyQueue:
    def __init__(self):
        self.input = []
        self.output = []
        # 스택 2개를 input output 설정

    def push(self, x):
        self.input.append(x)
        # 스택 input에다가 x 값 append

    def pop(self):
        # pop 할때 input 스택의 배열을 거꾸로 변경하는 과정이 필요
        # pop을 할때, input.pop()을 하여, output에 넣어준다.
        # input [1, 2, 3] -> output = [3, 2, 1]
        self.peek()
        return self.output.pop()

    def peek(self):
        if not self.output:
            # output가 비어있지 않은 경우에 output에 값을 넣으면 힘들어짐
            while self.input:
                self.output.append(self.input.pop())

        return self.output[-1]
        # input의 모든 값을 거꾸로 output에 넣어, output[-1]을 리턴

    def empty(self):
        return self.input == [] and self.output == []
```
