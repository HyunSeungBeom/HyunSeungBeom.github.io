---
title: "[코어 자바스크립트] this(1)"
date: 2022-12-15 22:07:28 +0900
categories: ["CS 지식"]
tags: []
tistory_id: 120
---

1\. 전역 공간에서의 this

\- 전역 공간에서 this는 전역 객체를 가리킨다. 개념상 전역 컨텍스트를 생성하는 주체가 바로 전역 객체이기 때문입니다. 브라우저 환경에서 전역객체는 window이고, Node.js 환경에서는 global 

전역 공간에서의 this(브라우저 환경)

```javascript
console.log(this);        // {alert: f(), atob: f(), blur: f(), btoa: f(), ... }
console.log(window);      // {alert: f(), atob: f(), blur: f(), btoa: f(), ... }
console.log(this === window); // true
```

전역 공간에서의 this(Node.js 환경)

```javascript
console.log(this);   //{ process: {title: 'node', version: 'v10.13.0',...}}
console.log(global); //{ process: {title: 'node', version: 'v10.13.0',...}}
console.log(this === global); //true
```

---

전역변수와 전역객체(1)

```javascript
var a = 1;
console.log(a);        // 1
console.log(window.a); // 1
console.log(this.a)    // 1
```

\- 전역공간에서의 this는 전역객체를 의미하므로 두 값이 같은 값을 출력하는 것은 당연하지만, 그 값이 1인 것은 의아하다.

\- 그 이유는 자바스크립트의 모든 변수는 실은 특정객체의 프로퍼티로서 동작하기 때문이다.

\- 사용자가 var 연산자를 이용해 변수를 선언하더라도 실제 자바스크립트 엔진은 특정 객체의 프로퍼티로 인식

\- 특정 객체란 바로 실행 컨텍스트의 LexicalEnvironment(이하 L.E라 합니다)

\- 실행컨텍스트는 변수를 수집해서 L.E의 프로퍼티로 저장, 이후 어떤 변수를 호출하면 L.E를 조회해서 일치하는 프로퍼티가 있을 경우 그 값을 반환한다. 전역 컨텍스트의 경우 L.E는 전역객체를 그대로 참조

\- '전역 변수를 선언하면 자바스크립트 엔진은 이를 전역객체의 프로퍼티로 할당'

\- a를 직접 호출 한 것은 (window.)이 생략된 것이라고 여겨도 무방하다.

---

전역변수와 전역객체(2)

```javascript
var a = 1;
window.b = 2;
console.log(a, window.a, this.a); // 1 1 1
console.log(b, window.b, this.b); // 2 2 2

window.a = 3;
b = 4;
console.log(a, window.a, this.a); // 3 3 3
console.log(b, window.b, this.b); // 4 4 4
```

\- 전역 공간에서는 var로 변수를 선언하는 대신 window의 프로퍼티에 직접할당하더라도 결과적으로 var로 선언한 것과 똑같이 동작함

---

```javascript
var a = 1;
delete window.a;                   //false
console.log(a, window.a, this a);  // 1 1 1
```

```javascript
var b = 2;
delete b;                   //false
console.log(b, window.b, this b);  // 2 2 2
```

```javascript
window.c = 3;
delete window.c;                  // true
console.log(c, window.c, this.c); // Uncaught ReferenceError: c is not defined
```

```javascript
window.d = 4;
delete d;                        // true
console.log(d, window.d, this.d) // Uncaught ReferenceError: d is not defined
```

\- 전역객체의 프로퍼티로 할당한 경우에는 삭제가 되는 반면 전역변수로 선언한 경우에는 삭제가 되지 않은 것을 확인할 수 있다.

\- 이는 사용자가 의도치 않게 삭제하는 것을 방지하는 차원에서 마련한 나름의 방어 전략이라고 해석됩니다.

---

2\. 메서드로서 호출할 때 그 메서드 내부에서의 this

함수 vs 메서드

\- 함수를 실행하는 방법은 여러가지가 있다. 가장 일반적인 두 가지는 함수로서 호출하는 경우와 메서드로서 호출하는 경우입니다.

\- 프로그래밍 언어에서 함수와 메서드는 미리 정의한 동작을 수행하는 코드 뭉치로, 이 둘을 구분하는 유일한 차이는 독립성에 있다.

\- 함수는 그 자체로 독립적인 기능을 수행하는 반면, 메서드는 자신을 호출한 대상 객체에 관한 동작을 수행합니다. 

---

함수로서 호출, 메서드로서 호출

```javascript
var func = function(x) {
	console.log(this, x);
};
func(1);		// Window {...} 1

var obj = {
	method: func
};
obj.method(2);  // {method: f} 2
```

\- 첫번째 줄에서 func라는 변수에 익명함수를 할당, 4번째 줄에서는 func를 호출했더니 this로 전역객체 Window가 출력, 6번째 줄에서는 obj라는 변수에 객체를 할당하는데, 그 객체의 method 프로퍼티에 앞에서 만든 func 함수를 할당

\- 마지막 줄에서는 obj의 method 프로퍼티에 할당한 값과 func 변수에 할당한 값은 모두 1번째 줄에서 선언한 함수를 참조한다.

\- 즉 원래의 익명함수는 그대로인데 이를 변수에 담아 호출한 경우와 obj 객체의 프로퍼티에 할당해서 호출한 경우에 this가 달라지는 것입니다.

\- 그렇다면 '함수로서 호출' 과 '메서드로서 호출'은 어떻게 구분? => 함수 앞에 점(.) 여부 있으면 메서드 없으면 함수

---

메서드로서 호출 - 점 표기법, 대괄호 표기법

```javascript
var obj = {
	method: function(x) { console.log(this, x)}
};
obj.method(1);		//{method:f} 1
obj['method'](2);	//{method:f} 2
```

\- 점 표기법이든 대괄호 표기법이든, 어떤 함수를 호출할 때 그 함수 이름 앞에 객체가 명시돼 있는 경우에는 메서드로 호출한 것이고, 그렇지 않은 모든 경우에는 함수로 호출한 것이다.

---

메서드 내부에서의 this

\- 어떤 함수를 메서드로서 호출하는 경우 호출 주체는 바로 함수명(프로퍼티명) 앞의 객체입니다.

\- 점 표기법의 경우 마지막 점 앞에 명시된 객체가 곧 this가 되는 것이다.

```javascript
var obj = {
	methodA: function() { console.log(this); },
    inner: {
		methodB: function() { console.log(this); }
    }
};

obj.methodA();			// { methodA: f, inner: {...}} (=== obj)
obj['methodA']();		// { methodA: f, inner: {...}} (=== obj)

obj.inner.methodB();	   // { methodB: f}			   (=== obj.inner)
obj.inner['methodB']();    // { methodB: f}			   (=== obj.inner)
obj['inner'].methodB();    // { methodB: f}			   (=== obj.inner)
obj['inner']['methodB'](); // { methodB: f}			   (=== obj.inner)
```
