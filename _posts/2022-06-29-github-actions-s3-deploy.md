---
title: "Github action과 S3를 이용한 배포(+ 도메인)"
date: 2022-06-29 17:37:53 +0900
categories: ["기타"]
tags: []
tistory_id: 103
render_with_liquid: false
---

실전주차에 와서 기획회의를 계속하다보니 코딩은 별로 하지못했고,

API가 나오기전까지 틀을 잡기 위해

 배포부터 하였다.

배포를 과제때부터 하다보니 자동적으로 외워졌다. ㅋㅋ

굳이 외울 필요없이 [https://docs.aws.amazon.com/ko\_kr/AmazonS3/latest/userguide/WebsiteHosting.html](https://docs.aws.amazon.com/ko_kr/AmazonS3/latest/userguide/WebsiteHosting.html)

> [Amazon S3를 사용하여 정적 웹 사이트 호스팅 - Amazon Simple Storage Service](https://docs.aws.amazon.com/ko_kr/AmazonS3/latest/userguide/WebsiteHosting.html)  
> 이 페이지에 작업이 필요하다는 점을 알려 주셔서 감사합니다. 실망시켜 드려 죄송합니다. 잠깐 시간을 내어 설명서를 향상시킬 수 있는 방법에 대해 말씀해 주십시오.

여기로 들어가서 설명을 보면서 해도 된다.

그래도 이제까지 한 것을 정리하자면..

**1\. 버킷을 생성한다.**

aws 홈페이지로 들어가서 메뉴로 들어가 S3가 있는 곳으로 들어간다.

그런다음에 버킷 만들기 버튼을 누르고, 버킷 이름을 사 놓았던 도메인 이름과 똑같이 해줘야 한다.

![](/assets/img/tistory/103/1.webp){: w="615" h="329" }

그리고 모든 사람이 볼 수 있게 해줄 것이기 때문에 퍼블릭 액세스 차단을 풀어준다!

![](/assets/img/tistory/103/2.webp){: w="788" h="605" }

그 다음으로 설정하고 싶은걸 설정하고 나 같은 경우에는 할게 없기 떄문에 그냥 버킷 만들기 버튼을 눌러 넘어갔다.

**2\. 버킷을 만들었으면 이제 그 버킷을 눌러서 권한 텝으로 넘어온다.**

살짝 내리다 보면 버킷 정책이라는 것이 있는데 거기에다가 

![](/assets/img/tistory/103/3.webp){: w="661" h="589" }

이렇게 넣어주고 저기 부분만 자신의 프로젝트 이름으로 바꿔준다.

변경 사항 저장을 해준다.

**3\. S3 버킷에 내 작업물 올리기**

하던 작업을 빌드시켜 이제 이 S3버킷에 올려보자 !

터미널에 가서 

```bash
yarn build
```

를 하고 나면 build내의 파일들이 생길 것인데 

![](/assets/img/tistory/103/4.webp){: w="1537" h="863" }

build 파일들을 객체 텝에 업로드 시키자 전부 !!!

업로드가 다 됐으면 속성 텝으러 넘어 온다.

속성 텝 맨 밑에 정적 웹 사이트 호스팅이 있는데 활성화 시켜야 한다.

활성화 시키면 호스팅 유형이 있는데 나 같은 경우에는 정적 웹 사이트 호스팅을 해줬고,

메인 페이지를 index.html로 해주었다.

![](/assets/img/tistory/103/5.webp){: w="628" h="600" }

그리고 변경 사항 저장을 하고 속성 텝 맨밑으로 와서 url을 누르면 S3 배포가 됐음을 알 수 있다!

**4\. Github action 배포**

이제 이 S3를 내가 푸쉬만하면 자동적으로 내가 배포한 사이트에서도 변경 됐음 한다.

먼저 자신이 했던 작업물 (코드)로 넘어와서

![](/assets/img/tistory/103/6.webp){: w="164" h="62" }

이렇게 폴더를 만든다 .github/workflows 안에 yml 파일이 있도록.

그리고 yml 파일안에

```yaml
# master-deploy-work.yml
name: master

on:
  push:
    branches:
      - master # master 브랜치에서 push 이벤트가 일어났을 때 실행

jobs:
  build:
    runs-on: ubuntu-18.04
    steps:
      - name: Checkout source code
        uses: actions/checkout@master

      - name: Cache node modules # node modules 캐싱
        uses: actions/cache@v1
        with:
          path: node_modules
          key: ${{ runner.OS }}-master-build-${{ hashFiles('**/yarn.lock') }}
          restore-keys: |
            ${{ runner.OS }}-build-
            ${{ runner.OS }}-

      - name: Install Dependencies
        run: yarn

      - name: Build
        run: yarn build

      - name: Deploy
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
        run: |
          aws s3 cp \
            --recursive \
            --region ap-northeast-2 \
            build s3://프로젝트 이름
```

맨 밑에 프로젝트 이름에 자신의 프로젝트 이름을 넣는다.

### IAM으로 AWS CLI 권한 생성

그리고 AWS로 넘어와서 메뉴에 I AM 이라는 걸 찾고 들어가자!

![](/assets/img/tistory/103/7.webp){: w="980" h="676" }

사용자 추가를 누르고 사용자 이름과 프로그래밍 방식 액세스 체크후 넘어가준다.

![](/assets/img/tistory/103/8.webp){: w="997" h="495" }

그리고 AmazonS3FullAccess를 추가하고 계속 넘어가다 보면

![](/assets/img/tistory/103/9.webp){: w="1015" h="548" }

.csv를 저장해 놓자 이 키는 절대 밖으로 노출시킴 안된다 !!!!!!!!!

![](/assets/img/tistory/103/10.webp){: w="1003" h="400" }

이제 이 키로 Github에 저장시켜줄것이다.

![](/assets/img/tistory/103/11.webp){: w="1003" h="825" }

오른쪽 상단에 New repository secret를 눌러서 AWS\_ACCESS\_KEY\_ID와 AWS\_SECRET\_ACCESS\_KEY를 아까 받았던 .csv 파일안에 KEY\_ID와 ACCESS\_KEY를 각각 넣어준다. 

완전 똑같이 작성해야 하므로 공백있음 안된다 !! 엔터도 안된다 !!

이제 다했다. 한번 작업했던 코드를 커밋하고 푸쉬를 해보자.

![](/assets/img/tistory/103/12.webp){: w="997" h="88" }

완료! 하핫..

**5\. 도메인 연결**

다시 AWS로 가서 메뉴에 route 53을 찾고 들어가보자!

![](/assets/img/tistory/103/13.webp){: w="789" h="394" }

그러면 이렇게 나오는데, DNS 관리 안에 있는 호스팅 영역 생성을 누르자.

![](/assets/img/tistory/103/14.webp){: w="813" h="568" }

도메인이름과 호스팅 영역을 퍼블릭으로해 모든 사람들이 볼 수 있도록 하자.

![](/assets/img/tistory/103/15.webp){: w="749" h="169" }

NS 유형에 저렇게 4가지가 나오는데 저걸 도메인 산곳으로 가서 네임서버 설정을 하자 !!

![](/assets/img/tistory/103/16.webp){: w="807" h="357" }

레코드를 생성하고 

![](/assets/img/tistory/103/17.webp){: w="586" h="197" }

확인하면 끝~~~~~~~~~~~~~~ 

참고한곳 )

[https://velog.io/@1nthek/GitHub-Action%EC%9C%BC%EB%A1%9C-AWS-S3%EC%97%90-%EB%B0%B0%ED%8F%AC-%EC%9E%90%EB%8F%99%ED%99%94](https://velog.io/@1nthek/GitHub-Action%EC%9C%BC%EB%A1%9C-AWS-S3%EC%97%90-%EB%B0%B0%ED%8F%AC-%EC%9E%90%EB%8F%99%ED%99%94)

> [GitHub Action으로 AWS S3에 배포 자동화](https://velog.io/@1nthek/GitHub-Action으로-AWS-S3에-배포-자동화)  
> 일반적으로는 EC2에 nginx나 apache를 띄우고, static 파일을 업로드하는 식으로 배포를 하는데, 단순히 Vue.js나 React같이 SPA로 된 프로젝트의 경우는 자바스크립트만 동작하면 되기에 서버가 필요없다

항해99 노션
