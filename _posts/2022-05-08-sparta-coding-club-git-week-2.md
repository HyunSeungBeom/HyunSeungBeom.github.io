---
title: "스파르타 코딩클럽 git [2주차강의]"
date: 2022-05-08 16:36:20 +0900
categories: ["항해99 사전준비"]
tags: []
tistory_id: 8
---

2주차에서는 협업할 때 어떻게 하는지에 대해서 배웠다.

협업 단계

**1단계. 누가 이 작업 할 것인지 정한다. - issue**

**2단계. 각자 맡은 것을 작업한다. - Branch**

**3단계. 각자 작업을 프로젝트에 합친다 - merge**

(경우에 따라), 작업한 내용을 리뷰하고 최종적으로 프로젝트에 반영한다. -PR후 merge

\- 브랜치(branch)는 특정 commit에서 갈라져나와서 따로 작업을 할 수 있다

\- 작업할 브랜치로 바꾸는 것을 체크아웃(checkout)이라고 한다. 체크아웃된 브랜치에만 commit이 반영

\- 브랜치의 작업 내역 commit 들을 다른 branch 로 합치는 것을 Merge(병합) 이라고 한다.

\- Merge(병합)하는 과정에서 같은 파일이 동일한 부분이 수정된 게 발견되면 Merge conflict(병합 충돌)이 발생한다.

![Merge conflict(병합 충돌)](/assets/img/tistory/8/1.webp){: w="697" h="325" }
_Merge conflict(병합 충돌)_

\- 충돌을 수정하려면 최종적으로 반영할 내역으로 고친 후에 merge commit하면 된다.

\- traking 한다는 것은 로컬 repo와 원격 repo의 특정 브랜치를 연결해 주는 것이다.

![](/assets/img/tistory/8/2.webp){: w="685" h="361" }
