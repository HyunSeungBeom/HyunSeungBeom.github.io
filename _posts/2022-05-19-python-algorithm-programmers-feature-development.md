---
title: "[파이썬 알고리즘] 프로그래머스 - 기능 개발"
date: 2022-05-19 13:07:08 +0900
categories: ["알고리즘"]
tags: []
tistory_id: 39
---

[https://programmers.co.kr/learn/courses/30/lessons/42586?language=python3](https://programmers.co.kr/learn/courses/30/lessons/42586?language=python3) 

> [코딩테스트 연습 - 기능개발](https://programmers.co.kr/learn/courses/30/lessons/42586?language=python3)  
> 프로그래머스 팀에서는 기능 개선 작업을 수행 중입니다. 각 기능은 진도가 100%일 때 서비스에 반영할 수 있습니다. 또, 각 기능의 개발속도는 모두 다르기 때문에 뒤에 있는 기능이 앞에 있는

**내가 푼 코드**

**if 문 안에서는 뇌에 흐름대로 잘 적었는데**

**else if 에서 좀 생각을 했던 것 같다.**

```python
def solution(progresses, speeds):
    answer = []
    time = 0  # 시간변수
    count = 0  # 카운팅변수

    while len(progresses):
        if (progresses[0] + time * speeds[0]) >= 100:
            progresses.pop(0)
            speeds.pop(0)
            count += 1

        else:
            if count > 0:
                answer.append(count)
                count = 0
            time += 1

    answer.append(count)
    return answer

# 입력 값 [93, 30, 55] [1, 30, 5]
# 93 + time*1 = 100 이 되려면 time에 7들어가야됨
# else문으로 빠져서 7번 반복해서 들어온다. -> 이제 30이 들어오는데 time이 이미
# 7이므로 if문 안으로 다시들어감 55가 들어올땐 55 + 5*7 != 100이므로
# else문으로 들어가서 count가 2니까 append해줘서 [2,]가 되고 다음건 0으로 초기화
# 55가 100일 될때 count 1이되고 다음 값이 없기때문에 while문 나와서 append 해주니까
# [2,1]이 된다.
```

**알고리즘 고수분들의 코드..**

```python
def solution(progresses, speeds):
    Q=[]
    for p, s in zip(progresses, speeds):
        if len(Q)==0 or Q[-1][0]<-((p-100)//s):
            Q.append([-((p-100)//s),1])
        else:
            Q[-1][1]+=1
    return [q[1] for q in Q]
```

역시 코드가 짧다.. 간결해..
