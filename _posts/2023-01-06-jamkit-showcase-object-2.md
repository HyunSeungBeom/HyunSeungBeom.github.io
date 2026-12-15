---
title: "jamkit 쇼케이스 오브젝트(2)"
date: 2023-01-06 14:09:37 +0900
categories: ["jamkit"]
tags: []
tistory_id: 122
---

### 파일 이름 규칙 우선 순위

\- jamkit에서는 파일 이름이 중요하다

\- showcase name을 통해 sbml, sbss 파일을 찾아낸 후 화면이 만들어졌지만, 우선 순위로 파일을 탐색한다.

\- 먼저 순위에 따른 sbml, sbss을 탐색한 후, 해당 sbml, sbss이 없을 경우 다음 순위의 파일들을 탐색

**1\. id - 특정 id를 지정하는 경우 (has-own-sbml = yes로 설정되어야 한다.)**

id: S\_MY\_PRACTICE3\_000001

S\_MY\_PRACTICE3\_000001\_cell.sbml/sbss를 찾는다

**2\. template - 템플릿을 지정하는 경우**

name: practice3

template: installed

showcase\_practice3\_installed\_cell.sbml/sbss를 찾는다.

**3\. name - 쇼케이스 이름을 지정하는 경우**

name: practice3

showcase\_practice3\_cell.sbml/sbss를 찾는다.

**4\. default - 아무것도 지정하지 않은 경우**

showcase\_default\_cell.sbml/sbss를 찾는다.

---

### data-script를 통한 데이터 연결

\- 스크립트를 이용해서 데이터를 넣을 수 있다. 

```plaintext
//catalog_home.sbml
=object showcase: data-script="feed_apps"
```

```javascript
function on_loaded(){
}

function feed_apps(keyword, location, length, sortkey, sortorder, handler){
	timeout(1, () => {
    	const url = "https://api.home.com/v0/jobs.json";
        fetch(url).then(function(response) {
        	if(response.ok) {
            	response.json().then(function(json) {
                	handler(json);
                });
             } else {
             	handler([]);
             }
          });
       })
  }
```

\- showcase name을 이용해서 데이터를 받았던 것을 data-script를 통해서 데이터를 넣었으므로, 화면(sbml, sbss) 연결 설정이 필요합니다.

\- 이때 사용되는 설정이 alternate-name입니다. alternate-name을 이용하여 화면으로 나타낼 특정 sbml&sbss 파일을 연결할 수 있다.

```javascript
//catalog_home.sbml
=object showcase: data-script="feed_apps", \  //데이터 연결
                  alternate-name="apps", \    //화면(sbml,sbss) 연결
                  style="showcase_list"       //스타일 연결
```

---

### sqlite와 data-script 비교

\* sqlite

```javascript
=object showcase: name="balance2", alternate-name="apps"
```

\- sqlite로 데이터 연결 시, name을 사용해 연결 한다.

\- data는 name을 통해 가져왔지만, alternate-name을 사용해 특정 연결 sbml을 지정하였기에, name으로 파일 이름 규칙이 적용된 showcase\_balance2\_cell.sbml로 연결되지 않는다.

\- name만 사용한다면, showcase\_balance2\_cell.sbml을 탐색한 후, showcase\_balance2\_cell.sbss의 layout이 적용된다.

---

### transient\_cell :  데이터 화면 렌더링 전 적용 화면

\- showcase\_apps\_cell 작업을 하다보면 아래의 에러가 계속 발생된다.

![](/assets/img/tistory/122/1.webp){: w="480" h="18" }

\- data를 불러오는 동안 sbml 파일의 화면 렌더링 또한 늦습니다. 이렇게 시간이 1초 이상 소요되어 화면에 렌더링되기 전에 사용하는 화면이 transient\_cell 이다.

\- 우선 적용 규칙을 떠올려 보면, showcase\_default\_transient\_cell은 우선 순위의 설정 파일들이 모두 없는 경우, 가장 마지막에 탐색되는 파일이다.

이 default\_transient 파일을 찾지 못하였다는 에러를 통해서 data가 연결되는 sbml, sbss뿐만 아니라 transient 관련 sbml, sbss도 같이 탐색됨을 알 수 있다.

![](/assets/img/tistory/122/2.webp){: w="793" h="262" }

showcase\_{name}\_cell의 레이아웃에 맞게 showcase\_{name}\_trasient\_cell을 완성한다.

![](/assets/img/tistory/122/3.webp){: w="634" h="168" }

위의 작업을 완료한 후, 결과 화면은 아래 이미지와 같다. 스크롤로 다음 데이터 연결 화면을 렌더링하기 전, 적용되는 transient 화면이다.

![](/assets/img/tistory/122/4.webp){: w="363" h="596" }

---

### object showcase의 다양한 property

| Property | value | Description |
| --- | --- | --- |
| preload-count | number | object showcase의 배치될 cell의 수보다 크게하여, 미리 일부 데이터를 화면에서 받아 놓는 설정 |
| keep-count | number | 새로운 데이터를 받을 때, 이전의 데이터는 메모리 최적화를 위해서 사라집니다. 가장 최근의 데이터를 기점으로 n개의 데이터를 유지하는 설정 |
| keeps-offscreen-cells | yes(boolean) | 스크롤하며 새로운 데이터를 받더라도 이전의 모든 데이터가 유지되도록 하는 설정입니다. |
| reloads-when-pull | yes(boolean) | 화면을 아래로 끌어 '새로고침'하는 설정 |
| eager-loading | yes(boolean) | 첫 로딩 시, 모든 데이터를 받아 놓는 설정 |
| max-cell-count | number | 스크롤이 적용되지 않도록 일부 데이터만 보여지는 설정 |
| first-cell | number | cell마다 고유의 index가 있는데 해당 index가 가장 상단으로 위치하도록 지정하는 설정 |

---

### empty cell: 검색 결과에 데이터가 없을 때 화면

\- 데이터가 없는 경우에는 showcase\_{name}\_empty.cell을 이용합니다.

\- empty\_cell은 데이터 연결 화면이 렌더링, transient 적용 전에 구현되므로 loading용으로도 사용할 수 있습니다.

\- 또한 데이터 연결화면에서 해당 데이터가 없는 경우 나타내는 화면으로 사용할 수 있습니다.

데이터가 들어오지 않으면 아래 화면과 같습니다.

![](/assets/img/tistory/122/5.webp){: w="822" h="130" }

![](/assets/img/tistory/122/6.webp){: w="358" h="597" }

**참고 가이드**

[쇼케이스 오브젝트 Day 2 - 잼킷 개발자 가이드 (gitbook.io)](https://thebookjam.gitbook.io/jamkit/tutorial/showcase-object-day2)
