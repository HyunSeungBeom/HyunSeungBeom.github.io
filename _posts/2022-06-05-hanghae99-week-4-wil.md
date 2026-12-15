---
title: "항해99 [4주차 WIL] - 1주차 React 개념정리"
date: 2022-06-05 14:01:17 +0900
categories: ["TIL"]
tags: []
tistory_id: 86
---

항해 99 4주차

주특기 공부 시작이다.

알고리즘 주차가 빨리 끝났으면 했는데

막상 주특기 들어와보니 더 할게많다..

React에서 가장 기초되는 라이플 사이클과 Hook에 대해 

정리를 하면서 머리속으로 집어 넣고자 한다.

### 라이프 사이클이란?

-   컴포넌트가 렌더링을 준비하는 순간부터, 페이지에서 사라질 때까지가 라이플 사이클이다.

![](/assets/img/tistory/86/1.webp){: w="928" h="541" }

-   컴포넌트는 생성되고 -> 수정(업데이트)되고 -> 사라진다.
-   생성은 처음으로 컴포넌트를 불러오는 단계
-   수정(업데이트)는 사용자의 행동(클릭, 데이터 입력 등)으로 데이터가 바뀌거나, 부모 컴포넌트가 렌더링할 때 업데이트 된다.

                             -  props가 바뀔 때

                             -  state가 바뀔 때

                             -  부모 컴포넌트가 업데이트 되었을 때(=리렌더링했을 때)

                             -  또는, 강제로 업데이트 했을 경우! (forceUpdate()를 통해 강제로 컴포넌트를 업데이트할 수 있습니다.)

-   제거는 페이지를 이동하거나, 사용자의 행동(삭제 버튼 클릭 등)으로 인해 컴포넌트가 화면에서 사라지는 단계이다.

### Hook 이란?

-   Hook 은 16.8 버전부터 새로 추가된 기능.
-   함수형 컴포넌트에서도 상태 값을 관리하거나 그 밖의 여러 React 기능을 사용할 수 있게 만들어준다.

### Hook 규칙

1) 오직 함수형 컴포넌트에서만 쓸 수 있다.

2) 컴포넌트의 최상위에서만 호출할 수 있다.

## Hook의 종류

#### useState()

-   useState()는 상태관리를 위한 훅이다.
-   useState()는 값을 넣어두고 참조하기 위한 변수(state 변수), 값을 바꿔주기 위한 함수를 반환한다.

```javascript
const [someValue, setValue] = useState("hi!");
```

구조 분해 할당

-   배열이나 객체의 속성을 해체해서 각각의 값을 개별 변수에 할당하게 해주는 것.
-   배열이나 딕셔너리의 \[\]나 {}를 제거하고 안에 담긴 걸 새 변수에 담는다고 생각하면 편하다
-   위의 예시 코드에서는, const \[someValue, setValue\] = useState(”hi!”); 에서 useState는 \[a, b\]를 리턴해주고 있고, a와 b를 한 번에 가져오기 위해 \[someValue, setValue\]로 받아오는 것이다.

#### useEffect()

-   useEffect()는 컴포넌트의 사이드 이펙트 관리를 위한 훅이다.
-   API에서 어떤 데이터를 가져오거나, 이벤트 리스터를 구독하거나 혹은 스피너를 띄워주거나 등등의 작업을 사이드 이펙트라고 한다.

```javascript
useEffect(() => {
  if(is_loaded){
    window.alert("hi! im ready! ٩(๑•̀o•́๑)و");
  }
  return () => {
    window.alert("bye!");
  }
}, [is_loaded]);
```

-   위에서 보이시다시피 useEffect의 인자는 2개인데
-   첫번째 인자는 컴포넌트가 화면에 그려질 때(처음 그려질 때와 수정되어 다시 그려질 때 모두!) 실행할 함수
-   두번째 인자는 디펜던시 어레이라고 부르고, 의존성 배열이다. 배열에 넣은 어떤 값이 변했을 때 useEffect에 넘긴 첫번째 인자를 다시 실행한다.
-   return () => {} 부분을 clean up이라고 부른다. 컴포넌트가 화면에서 사라질 때 마지막으로 정리한다는 뜻, 이벤트 리스너 등을 구독해제할 때 주로 여기서한다.

#### useCallBack()

-   useCallBack()는 함수를 메모이제이션 하기 위한 훅이다.
-   메모이제이션이란 메모리 어딘가에 저장해두고 두고두고 써먹겠다는 뜻
-   주로 자식 컴포넌트에게 전달해주는 콜백 함수를 메모이제이션할 때 쓴다.

```javascript
const myNewFunction = useCallback(() => {
 console.log("hey!", need_update);
}, [need_update]);
```

-   인자가 2개이다.
-   첫번째 인자는 실행할 콜백 함수이다.
-   두 번째 인자는 디펜던시 어레이이고, 배열에 넣은 어떤 값이 변했을 때 콜백함수를 새로 생성하고 다시 메모이제이션 한다.

#### useRef()

-   useRef()는 ref객체를 다루기 위한 훅이다.
-   쉽게 설명하면 도플갱어 박스
-   어떤 값을 넣어주면 그 값으로 초기화된 변경 가능한 ref 객체를 반환해준다.

```jsx
const Input = () => {

  const input_ref = React.useRef(null);

  const clicker = (input_ref) => {
    console.log(input_ref);
  }

  return (
    <>
      <input ref={input_ref}/>
      <button onClick={clicker}>button</button>
    </>
  );
}
```
