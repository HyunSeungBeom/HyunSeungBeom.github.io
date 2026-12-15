---
title: "항해99 [5주차 WIL] - (1~2)주차 주특기React"
date: 2022-06-12 18:01:32 +0900
categories: ["TIL"]
tags: []
tistory_id: 92
---

1주차 과제를 하면서 쓴 기능 

리덕스 사용법, 스타일 컴포넌트, 컴포넌트 분리, 리엑트 훅 , 타입스크립트

## 1\. Redux

### Redux의 기본 개념 : 3가지 원칙

1\. Single source of truth

-   동일한 데이터는 항상 같은 곳에서 가지고 온다.
-   즉, 스토어라는 하나뿐인 데이터 공간이 있다는 의미이다

2\. State is read-only

-   리액트에서는 setState 메소드를 활용해야만 상태 변경이 가능하다.
-   리덕스에서도 액션이라는 객체를 통해서만 상태를 변경할 수 있다.

3\. Changes are made with pure functions

-   변경은 순수함수로만 가능하다.
-   리듀서와 연관되는 개념이다.
-   Store(스토어) – Action(액션) – Reducer(리듀서)

![](/assets/img/tistory/92/1.webp){: w="919" h="492" }

**Store(스토어)**

Store(스토어)는 상태가 관리되는 오직 하나의 공간.

-   컴포넌트와는 별개로 스토어라는 공간이 있어서 그 스토어 안에 앱에서 필요한 상태를 담는다.
-   컴포넌트에서 상태 정보가 필요할 때 스토어에 접근한다.

**Action(액션)**

Action(액션)은 앱에서 스토어에 운반할 데이터를 말한다.

Action(액션)은 자바스크립트 객체 형식으로 되어있다.

**Reducer(리듀서)**

-   Action(액션)을 Store(스토어)에 바로 전달하는 것이 아니다.
-   Action(액션)을 Reducer(리듀서)에 전달해야한다.
-   Reducer(리듀서)가 주문을 보고 Store(스토어)의 상태를 업데이트하는 것이다.
-   Action(액션)을 Reducer(리듀서)에 전달하기 위해서는 dispatch() 메소드를 사용해야한다.

> Action(액션) 객체가 dispatch() 메소드에 전달된다.  
> dispatch(액션)를 통해 Reducer를 호출한다.  
> Reducer는 새로운 Store를 생성한다.

### Redux의 장점

-   상태를 예측 가능하게 만든다. (순수함수를 사용하기 때문)
-   유지보수 (복잡한 상태 관리와 비교)
-   디버깅에 유리 (action과 state log 기록 시) → redux dev tool (크롬 확장)
-   테스트를 붙이기 용의 (순수함수를 사용하기 때문)

## 2\. Styled-component

CSS나 SASS같이 class, id, tag name를 가져와 쓰지 않고, 스타일 지정된 컴포넌트 생성하여 Tag 쓰듯 스타일컴포넌트를 쓰는 것을 말한다. 즉, 리액트에서 ui단위를 나누어 컴포넌트화 하듯, 스타일을 컴포넌트화 하여 재사용이 가능하며 전역에서 중첩 사용되지 않게 (컴포넌트 자체에서만 적용됨) 만들어준다.

## 3\. 타입스크립트

1\. Type

타입을 직접 지정해주고 컴파일 시점에 에러를 잡아 낼 수 있다.

```typescript
const myName: string = "9bin";
```

만약 변수에 string타입이 아닌 다른 타입을 지정해주면 Error가 발생한다.

2\. interface

인터페이스는 일반적으로 타입 체크를 위해 사용되며 typealias와 유사한 기능을 한다. 여러가지 타입을 갖는 프로퍼티로 이루어진 새로운 타입을 정의한다.

```css
export interface Person {
	name: string;
  	age: number;
  	address: string;
}
```

export를 사용하여 외부 파일에서도 사용할 수 있다.

3\. type alias

인터페이스와 비슷한 동작을 하지만 default값을 지정할 수 있다는 점이 다르다. 타입 앨리어스는 extends 나 implements가 될 수 없으므로 상속을 통해 확장이 필요하다면 타입엘리어스보다 인터페이스가 유리하다.

```css
 type Person {
	name: string;
  	age: number;
  	address: string;
}
```

4\. generics

제네릭은 타입스크립트에서 함수, 클래스, interface, type을 정의하는 시점에 매개변수나 반환값의 타입을 선언하기 어려운 경우 사용 한다.

```javascript
function MyParams<T>(param: T) {
	return {param}
}

const params = MyParams(10);
```

\< T > 는 컨벤션이며 제네릭에 해당하는 타입에는 어떤 타입이라도 들어올 수 있게 되며 Myparams는 인수 타입에 의해(number) 타입 매개변수가 결정된다.

## 느낀점.

리액트 시작을 타입스크립트로 해서 헷갈리는 부분도 많고, 오류도 많이 생기고 그렇지만 명시적인 정적 타입 지정으로 개발자의 의도를 명확하게 코드로 기술할 수 있어 익숙해지면 많은 장점이 있는 것 같다. 또 구글에 있는 많은 개발자료를 잘 활용하면 무엇이든 만들 수 있다는 것도 알아서 구글링 연습도 많이 필요한 시점이다. 

개발자는 생각보다 기록을 많이 해야된다는 생각을 가지게 되었다.

2주차에서도 많은 구글링과 많은 자료들을 보면서 성장을 해야 된다는 생각을 하였다.

출처

[https://velog.io/@9bin08/Typescript%EB%A5%BC-%EC%93%B0%EB%8A%94-%EC%9D%B4%EC%9C%A0](https://velog.io/@9bin08/Typescript%EB%A5%BC-%EC%93%B0%EB%8A%94-%EC%9D%B4%EC%9C%A0)

> [Typescript를 쓰는 이유](https://velog.io/@9bin08/Typescript를-쓰는-이유)  
> 사람들이 하도 TS를 사용해야 된다. 라고 강조하길래 TS를 쓰는 이유에 대해 정리를 해봤다.결국엔 JS라고 표현했지만 결과론 적으로 보면 TS은 JS의 상위 확장이다. Javascript + Type = TypeScript 자바스

[https://velog.io/@hwang-eunji/Styled-Components-%EB%A6%AC%EC%95%A1%ED%8A%B8-%EC%8A%A4%ED%83%80%EC%9D%BC-%EC%BB%B4%ED%8F%AC%EB%84%8C%ED%8A%B8](https://velog.io/@hwang-eunji/Styled-Components-%EB%A6%AC%EC%95%A1%ED%8A%B8-%EC%8A%A4%ED%83%80%EC%9D%BC-%EC%BB%B4%ED%8F%AC%EB%84%8C%ED%8A%B8)

> [Styled Components #1 Basic : 리액트 스타일 컴포넌트 기초](https://velog.io/@hwang-eunji/Styled-Components-리액트-스타일-컴포넌트)  
> Styled Components? CSS나 SASS같이 class, id, tag name를 가져와 쓰지 않고, 스타일 지정된 컴포넌트 생성하여 Tag 쓰듯 스타일컴포넌트를 쓰는 것을 말한다. 즉, 리액트에서 ui단위를 나누어 컴포넌트화 하

[https://hanamon.kr/redux%EB%9E%80-%EB%A6%AC%EB%8D%95%EC%8A%A4-%EC%83%81%ED%83%9C-%EA%B4%80%EB%A6%AC-%EB%9D%BC%EC%9D%B4%EB%B8%8C%EB%9F%AC%EB%A6%AC/](https://hanamon.kr/redux%EB%9E%80-%EB%A6%AC%EB%8D%95%EC%8A%A4-%EC%83%81%ED%83%9C-%EA%B4%80%EB%A6%AC-%EB%9D%BC%EC%9D%B4%EB%B8%8C%EB%9F%AC%EB%A6%AC/)

> [Redux(리덕스)란? (상태 관리 라이브러리) - 하나몬](https://hanamon.kr/redux란-리덕스-상태-관리-라이브러리/)  
> Redux(리덕스)란? 무엇인지 부터 간단한 실습까지 (상태 관리 라이브러리 리덕스 알아보기) ⚡️ Redux(리덕스)란? Redux(리덕스)란 JavaScript(자바스트립트) 상태관리 라이브러리이다. Redux(리덕스)의
