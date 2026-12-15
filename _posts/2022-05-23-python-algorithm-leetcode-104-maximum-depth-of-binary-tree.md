---
title: "[파이썬 알고리즘] 104.leetcode _ 이진트리의 최대 깊이"
date: 2022-05-23 16:18:46 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 49
---

[https://leetcode.com/problems/maximum-depth-of-binary-tree](https://leetcode.com/problems/maximum-depth-of-binary-tree)

> [Maximum Depth of Binary Tree - LeetCode](https://leetcode.com/problems/maximum-depth-of-binary-tree/)  
> Level up your coding skills and quickly land a job. This is the best place to expand your knowledge and get prepared for your next interview.

![](/assets/img/tistory/49/1.webp){: w="396" h="758" }

이진트리 강의에 있는 코드다.

필수적인 이해가 필요하다.

test\_max\_depth.py

```python
from collections import deque

from binarytree.prac import make_tree_by

def test_max_depth(lst):
    root = make_tree_by(lst, 0)
    if not root:
        return 0

    q = deque([root])
    depth = 0

    while q:
        depth += 1
        for _ in range(len(q)):
            cur = q.popleft()
            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)

    return depth


assert test_max_depth(lst=[]) == 0
assert test_max_depth(lst=[3, 9, 20, None, None, 15, 7]) == 3
```

structures.py

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

prac.py

```python
from binarytree.structures import TreeNode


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

여기서 structures.py랑 prac.py는 완벽하게 이해하고 넘어가야 한다. 다음에 또 나온다.
