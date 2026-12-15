---
title: "[파이썬 문법] 제너레이터"
date: 2022-05-17 13:23:56 +0900
categories: ["문법", "파이썬"]
tags: []
tistory_id: 29
---

**제너레이터(Generator)**

\- **루프의 반복(lteration) 동작을 제어할 수 있는 루틴 형태**를 말한다.

\- **yield 구문을 사용하면 제너레이터를 리턴**할 수 있다.

\- 기존의 함수는 return 구문을 맞닥뜨리면 값을 리턴하고 모든 함수의 동작을 종료하지만, **yield는 제너레이터가 여기까지 실행 중이던 값을 내보낸다는 의미**로, 중간값을 리턴한 다음 함수는 종료되지 않고 계속해서 맨 끝에 도달할 때까지 실행된다.

```python
def get_natural_number():
    n = 0
    while True:
        n += 1
        yield n
```

```python
print(get_natural_number())
```

\<generator object get\_natural\_number at 0x000001D0EA1DCCF0>

다음 값을 생성하려면 next()로 추출하면 된다. 

```python
g= get_natural_number()
for _ in range(0, 100):
    print(next(g))
```

![1에서부터 100까지 출력](/assets/img/tistory/29/1.webp){: w="36" h="201" }
_1에서부터 100까지 출력_

여러 타입의 값을 하나의 함수에서 생성하는 것도 가능

```python
def generator():
    yield 1
    yield 'string'
    yield True


g = generator()
print(next(g))
print(next(g))
print(next(g))
```

![](/assets/img/tistory/29/2.webp){: w="72" h="75" }
