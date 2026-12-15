---
title: "정규식 패턴 예제"
date: 2025-03-07 19:32:51 +0900
categories: ["기타"]
tags: []
tistory_id: 141
---

## 예제 1: 특정 단어로만 이루어진 문자열 검사

이 문제는 문자열이 apple, banana, cherry만으로 이루어졌는지 확인하는 문제입니다. 중간에 다른 단어가 들어가면 안 됩니다.

```javascript
function solution(words) { 
	const pattern = /^(apple|banana|cherry)+$/; // apple, banana, cherry만 반복 가능
	return words.filter(word => pattern.test(word)).length;
}
console.log(solution(["apple", "banana", "applebanana", "cherrycherry"])); // 4
console.log(solution(["apple", "orange", "banana"])); // 2
```

#### 설명

-   ^(apple|banana|cherry)+$: 문자열의 시작과 끝이 apple, banana, cherry만 반복되는 경우를 매칭합니다.
-   filter를 사용하여 해당 패턴에 맞는 단어만 골라낸 후 그 개수를 반환합니다.

---

## 예제 2: 문자열에 특정 단어가 두 번 이상 연속해서 나타나는지 검사

이 문제는 문자열에 특정 단어가 연속해서 두 번 이상 나타나는지 확인하는 문제입니다.

```javascript
function solution(words) {
	const pattern = /(apple|banana|cherry)\1+/; // apple, banana, cherry가 연속으로 두 번 이상 반복되는지 체크
	return words.filter(word => pattern.test(word)).length;
}
console.log(solution(["appleapple", "bananaapple", "cherrycherry", "applebanana"])); // 2
console.log(solution(["apple", "banana", "cherry"])); // 0
```

#### 설명

-   (apple|banana|cherry)\\1+: apple, banana, cherry가 두 번 이상 연속으로 나타나는지 검사합니다. \\1+는 첫 번째 그룹이 한 번 이상 반복되는 경우를 매칭합니다.

---

## 예제 3: 알파벳이 특정 순서로만 나오는 문자열 검사

이 문제는 문자열에 알파벳이 a부터 z까지 순차적으로만 나오도록 요구하는 문제입니다.

```javascript
function solution(words) {
	const pattern = /^[a-z]+$/; // 알파벳만 포함된 문자열
    return words.filter(word => pattern.test(word)).length;
}
console.log(solution(["abc", "abcd", "abcdz", "bacd"])); // 3
console.log(solution(["abc123", "xyz!", "a", "bcde"])); // 3
```

#### 설명

-   ^\[a-z\]+$: 문자열이 오직 소문자 알파벳만 포함하고 있는지 확인합니다. a부터 z까지의 소문자만 포함되도록 매칭합니다.
-   filter를 사용하여 해당 패턴에 맞는 단어만 골라낸 후 그 개수를 반환합니다.

---

## 예제 4: 특정 문자열이 중복 없이 정확히 한 번만 등장하는지 검사

이 문제는 문자열 내에 cat, dog, bird가 각각 정확히 한 번만 나타나는지 확인하는 문제입니다.

```javascript
function solution(words) {
    const pattern = /^(?!.*(cat|dog|bird).*\1)(cat|dog|bird)+$/;// cat, dog, bird가 각각 정확히 한 번만 나오도록 체크
    return words.filter(word => pattern.test(word)).length; 
}
console.log(solution(["catdogbird", "dogcatbird", "catdog", "catdogbirddog"])); // 2
console.log(solution(["catdog", "dogcat", "cat", "bird"])); // 4
```

#### 설명

-   ^(?!.\*(cat|dog|bird).\*\\1): cat, dog, bird가 각각 중복되지 않도록 하는 조건입니다. ?!는 부정형 전방탐색을 사용하여 cat, dog, bird가 두 번 이상 등장하지 않도록 매칭합니다.
-   (cat|dog|bird)+: cat, dog, bird가 하나 이상 반복되어야 한다는 조건입니다.

---

### 예제 5: 이메일 형식이 맞는지 검사

이 문제는 이메일 형식이 맞는지 확인하는 문제입니다. 이메일은 username@domain.com 형식을 따라야 합니다.

```javascript
function solution(emails) {
    const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}$/;
    return emails.filter(email => pattern.test(email)).length; 
}
console.log(solution(["test@example.com", "hello@world", "abc@domain.co", "user@site.com"])); // 3
console.log(solution(["test@example", "hello@world", "abc@domain"])) // 0
```

설명

-   ^\[a-zA-Z0-9.\_%+-\]+@\[a-zA-Z0-9.-\]+\\.\[a-zA-Z\]{2,4}$: 이 정규식은 이메일 주소의 기본 형식(username@domain.com)을 검사합니다. +는 한 번 이상 반복을 의미하고, @는 @ 문자를, \\.은 점(.)을 포함하는지 확인합니다.
