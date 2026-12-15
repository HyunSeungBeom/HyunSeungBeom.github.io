---
title: "항해99 [3주차 WIL] - 2주차 알고리즘 개념정리"
date: 2022-05-29 20:52:38 +0900
categories: ["TIL"]
tags: []
tistory_id: 69
---

2주차에선 이진 트리, 힙, 정렬, 이진 탐색을 배웠다.

정리를 해보겠다.

이미 한번 블로그에 정리한적이 있지만..

다시 한번 복습할 겸 WIL을 작성하게 됐다.

점점 알고리즘에 익숙해지는 것 같다.

마지막 3주차 알고리즘 때도 열심히 달려야지!

> 이진트리란?

\- 이진트리란 자식노드가 최대 두 개인 노드들로 구성된 트리이다. 이진트리에는 정이진트리(full binary tree), 완전 이진트리(complete binary tree), 균형 이진트리(balanced binary tree) 등이 있다.

\- 정이진트리는 모든 레밸에서 노드들이 꽉 채워진 이진트리다.

![정이진트리](/assets/img/tistory/69/1.webp){: w="307" h="101" }
_정이진트리_

\- 레벨에 따른 노드 수

0 레벨 : 2^0

1 레벨 : 2^1

2 레벨 : 2^2

3 레벨 : 2^3

k 레벨 : 2^k

total = 2^(k+1) -1

\- 완전이진트리는 마지막 레벨을 제외한 모든 레벨에서 노드들이 꽉 채워진 이진트리

![완전이진트리](/assets/img/tistory/69/2.webp){: w="294" h="93" }
_완전이진트리_

\- 정이진트리와 완전이진트리는 다음처럼 1차원 배열(array)로도 표현이 가능하다.

![](/assets/img/tistory/69/3.webp){: w="1397" h="457" }

\- 어떤 노드의 인덱스를 index, 왼쪽 자식노드의 인덱스를 left\_index, 오른쪽 자식노드의 인덱스를 right\_index로 선언하면 다음과 같은 관계를 지닌다.

```plaintext
left_index = 2 * index + 1
right_index = 2 * index + 2
```

\-균형 이진트리는 모든 잎새노드의 깊이 차이가 많아야 1인 트리를 가리킨다. 균형 이진트리는 예측 가능한 깊이를 가지며, 노드가 n개인 균형이진트리의 깊이는 log n을 내림한 값이 된다.

![균형 이진트리](/assets/img/tistory/69/4.webp){: w="288" h="104" }
_균형 이진트리_

> 완전 이진트리 구현 코드

```python
def make_tree_by(lst, idx):
    parent = None
    if idx < len(lst):
        value = lst[idx]
        if value == None:
            return

        parent = TreeNode(value)
        parent.left = make_tree_by(lst, 2 * idx + 1)    #left 인덱스 값은 2*idx+1
        parent.left = make_tree_by(lst, 2 * idx + 2)    #right 인덱스 값은 2*idx+2

    return parent
```

---

> 힙이란?

\- 완전 이진 트리의 일종으로 우선순위 큐를 위하여 만들어진 자료구조이다.

\- 여러 개의 값들 중에서 최댓값이나 최솟값을 빠르게 찾아내도록 만들어진 자료구조이다.

\- 힙은 일종의 반정렬 상태(느슨한 정렬 상태)를 유지한다.

1\. 큰 값이 상위 레벨에 있고 작은 값이 하위 레벨에 있다는 정도

2\. 간단히 말하면 부모 노드의 키 값이 자식 노드의 키 값보다 항상 큰(작은) 이진 트리를 말한다.

\- 힙 트리에서는 중복된 값을 허용한다. ( 이진 탐색 트리에서는 중복된 값을 허용하지 않는다.)

> 힙 종류

-   최대 힙(max heap)

 - 부모 노드의 키 값이 자식 노드의 키 값보다 크거나 같은 완전 이진 트리

 -  key(부모 노드) >= key(자식노드)

-   최소 힙(min heap)

\- 부모 노드의 키 값이 자식 노드의 키 값보다 작거나 같은 완전 이진 트리

\- key(부모 노드) \<= key(자식 노드)

![](/assets/img/tistory/69/5.webp){: w="1600" h="638" }

> 최대 힙 구현 코드

```python
class BinaryMaxHeap:
    def __init__(self):
        # 계산 편의를 위해 0이 아닌 1번째 인덱스부터 사용한다.
        self.items = [None]

    def __len__(self):
        # len() 연산을 가능하게 하는 매직 메서드 덮어쓰기(Override).
        return len(self.items) - 1

    def _percolate_up(self):
        # percolate: 스며들다.
        cur = len(self)
        # left 라면 2*cur, right 라면 2*cur + 1 이므로 parent 는 항상 cur // 2
        parent = cur // 2

        while parent > 0:
            if self.items[cur] > self.items[parent]:
                self.items[cur], self.items[parent] = self.items[parent], self.items[cur]

            cur = parent
            parent = cur // 2

    def _percolate_down(self, cur):
        biggest = cur
        left = 2 * cur
        right = 2 * cur + 1

        if left <= len(self) and self.items[left] > self.items[biggest]:
            biggest = left

        if right <= len(self) and self.items[right] > self.items[biggest]:
            biggest = right

        if biggest != cur:
            self.items[cur], self.items[biggest] = self.items[biggest], self.items[cur]
            self._percolate_down(biggest)

    def insert(self, k):
        self.items.append(k)
        self._percolate_up()

    def extract(self):
        if len(self) < 1:
            return None

        root = self.items[1]
        self.items[1] = self.items[-1]
        self.items.pop()
        self._percolate_down(1)

        return root
```

---

> 이진 탐색이란?

\-데이터가 정렬돼 있는 배열에서 특정한 값을 찾아내는 알고리즘이다. 배열의 중간에 있는 임의의 값을 선택하여 찾고자 하는 값 X와 비교한다. X가 중간 값보다 작으면 중간 값을 기준으로 좌측의 데이터들을 대상으로, X가 중간값보다 크면 배열의 우측을 대상으로 다시 탐색한다. 동일한 방법으로 다시 중간의 값을 임의로 선택하고 비교한다. 해당 값을 찾을 때 까지 이 과정을 반복한다.

\- 스무고개라 생각하면 된다.

![](/assets/img/tistory/69/6.webp){: w="1056" h="450" }

> 이진 탐색 구현 코드

```python
def binary_search(nums, target):
    def bs(start, end):
        if start > end:
            return -1

        mid = (start + end) // 2

        if nums[mid] < target:
            return bs(mid + 1, end)
        elif nums[mid] > target:
            return bs(start, mid - 1)
        else:
            return mid

    return bs(0, len(nums) - 1)
```

---

참고 한곳

[https://ratsgo.github.io/data%20structure&algorithm/2017/10/21/tree/](https://ratsgo.github.io/data%20structure&algorithm/2017/10/21/tree/)

> [트리(tree)와 이진트리(binary tree) · ratsgo's blog](https://ratsgo.github.io/data%20structure&algorithm/2017/10/21/tree/)  
> 이번 글에서는 다양한 분야에서 널리 쓰이고 있는 자료구조인 트리(tree)와 트리의 일종인 이진트리(binary tree)에 대해 살펴보도록 하겠습니다. 힙 정렬이 뭔지 알아보려면 여러가지 개념을 먼저

[https://gmlwjd9405.github.io/2018/05/10/data-structure-heap.html](https://gmlwjd9405.github.io/2018/05/10/data-structure-heap.html)

> [\[자료구조\] 힙(heap)이란 - Heee's Development Blog](https://gmlwjd9405.github.io/2018/05/10/data-structure-heap.html)  
> Step by step goes a long way.

[https://cjh5414.github.io/binary-search/](https://cjh5414.github.io/binary-search/)

> [이진 탐색(Binary Search) 알고리즘 개념 이해 및 추가 예제](https://cjh5414.github.io/binary-search/)  
> Jihun's Development Blog
