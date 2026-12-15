---
title: "[파이썬 문법] is  vs  =="
date: 2022-05-17 14:30:07 +0900
categories: ["문법", "파이썬"]
tags: []
tistory_id: 30
---

파이썬의 비교 연산자 중 is와 ==가 있다. 이 둘의 관계는 파이썬의 객체 구조와 관련이 깊다.

먼저 is는 **id() 값을 비교하는 함수**다. None은 널(null)로서 값 자체가 정의되어 있지 않으므로 ==로 비교가 불가능하다. 따라서 다음과 같이 is로만 비교가 가능하다.

```python
if a is None:
    pass
```

\== 는 비교하는 연산자이다.

```python
a = [1, 2, 3]
print(a == a)
print(a == list(a))
print(a is a)
print(a is list(a))
```

![](/assets/img/tistory/30/1.webp){: w="68" h="86" }

값은 똑같지만 list()로 한 번 더 묶어주면, 별도의 객체로 복사가 되고 **다른 ID를 갖게 된다.** 따라서 is는 False

```python
a = [1, 2, 3]
print(a == copy.deepcopy(a))
print(a is copy.deepcopy(a))
```

![](/assets/img/tistory/30/2.webp){: w="63" h="53" }

copy.deepcopy()로 복사한 결과 또한 값은 같지만 ID는 다르기 때문에, ==로 비교하면 True, is로 비교할 경우 False
