---
title: "[파이썬 알고리즘]938.leetcode - 이진 탐색 트리(BST) 합의 범위"
date: 2022-05-25 00:23:09 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 53
---

![](/assets/img/tistory/53/1.webp){: w="395" h="536" }

![](/assets/img/tistory/53/2.webp){: w="400" h="638" }

### 문제

이진 탐색 트리(BST)가 주어졌을 때 L 이상 R 이하의 값을 지닌 노드의 합을 구하라.

### 설명

7이상 15이하인 또 다른 노드는 10이 있으면 따라서 결과는 7 + 10 + 15 = 32가 된다.

1) 브루트 포스 풀이

```python
def rangeSumBST(self, root:TreeNode, L: int, R: int) -> int:
    if not root:
        return 0

    #노드의 값이 L과 R 사이일 때만 값을 부여하고, 아닐 경우에는 0을 취해 계속 더해 나간다.
    return (root.val if L <= root.val <= R else 0) + \  
            self.rangeSumBST(root.left, L, R) + \
            self.rangeSumBST(root.right, L, R)
```

2) 반복 구조 DFS로 필요한 노드 탐색

```python
def rangeSumBST(self, root:TreeNode, L: int, R: int) -> int:
    stack, sum = [root], 0
    # 스택 이용 필요한 노드 DFS 반복
    while stack:
        node = stack.pop()
        if node:
            if node.val > L:
                stack.append(node.left)
            if node.val < R:
                stack.append(node.right)
            if L <= node.val <= R:
                sum += node.val

    return sum
```
