---
title: "[JavaScript] 객체"
date: 2022-06-03 21:48:52 +0900
categories: ["CS 지식"]
tags: []
tistory_id: 82
---

객체란

-   오직 한 타입의 데이터만 담을 수 있는 원시형과 달리, 다양한 데이터를 담을 수 있다.
-    key로 구분된 데이터 집합, 복잡한 개체를 저장할 수 있다.
-   {...} \<= 중괄호 안에 여러 쌍의 프로퍼티를 넣을 수 있다.  ( 프로퍼티는 key: value 로 구성, key에는 문자형, value에는 모든 자료형이 들어 갈 수 있다.)

상수 재할당

-   const로 선언된 객체는 수정될 수 있다.
-   const로 선언된 객체는 객체에 대한 참조를 변경하지 못한다는 것을 의미
-   즉, 객체의 프로퍼티는 보호되지 않는다.

```javascript
const myhome ={
	location: "제주",
    floor: "4",
 }

 myhome.location = "서울"; 

 console.log(myhome) // 위치가 바뀜!

 myhome = {location: "서귀포", floor: "123"}; // 여기선 에러
                                              // 프로퍼티는 변경이 되지만, 객체 자체 재할당 x
```
