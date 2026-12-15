---
title: "[파이썬 알고리즘] 75.leetcode - Sort Colors"
date: 2022-05-27 17:09:43 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 65
---

[https://leetcode.com/problems/sort-colors/](https://leetcode.com/problems/sort-colors/)

> [Sort Colors - LeetCode](https://leetcode.com/problems/sort-colors/)  
> Level up your coding skills and quickly land a job. This is the best place to expand your knowledge and get prepared for your next interview.

![](/assets/img/tistory/65/1.webp){: w="502" h="617" }

문제 설명

\- 빨간색을 0, 흰색을 1, 파란색을 2라 할 때 순서대로 인접하는 제자리 정렬을 수행하라

입력

\[2, 0, 2, 1, 1, 0\]

출력

\[0, 0, 1, 1, 2, 2\]

코드

```python
from typing import List


def sortColors(self, nums: List[int]) -> None:
    red, white, blue = 0, 0, len(nums)

    while white < blue:
        if nums[white] < 1:
            nums[red], nums[white] = nums[white], nums[red]
            white += 1
            red += 1
        elif nums[white] > 1:
            blue -= 1
            nums[white], nums[blue] = nums[blue], nums[white]
        else:
            white += 1

    return nums


print(sortColors(self="", nums=[2, 0, 2, 1, 1, 0]))
```
