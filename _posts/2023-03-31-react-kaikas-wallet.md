---
title: "React와 Kaikas 지갑 연동하기"
date: 2023-03-31 14:22:24 +0900
categories: ["CS 지식"]
tags: []
tistory_id: 128
---

### React Kaikas 지갑 연동하기

Kaikas는 klaytn 기반 지갑이므로 react 에서 쉽게 사용하기 위해 caver-js라는 라이브러리를 설치해야 한다. 근데 최신버전으로 다운하게 되면 다음 에러를 보게 된다.  
ERROR in ./node\_modules/caver-js/packages/caver-core-requestmanager/caver-providers-http/src/index.js 30:13-28 Module not found: Error: Can't resolve 'http' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-core-requestmanager\\caver-providers-http\\src' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "http": require.resolve("stream-http") }' - install 'stream-http' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "http": false } ERROR in ./node\_modules/caver-js/packages/caver-core-requestmanager/caver-providers-http/src/index.js 31:14-30 Module not found: Error: Can't resolve 'https' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-core-requestmanager\\caver-providers-http\\src' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "https": require.resolve("https-browserify") }' - install 'https-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "https": false } ERROR in ./node\_modules/caver-js/packages/caver-core-requestmanager/caver-providers-ws/src/helpers.js 11:14-28 Module not found: Error: Can't resolve 'url' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-core-requestmanager\\caver-providers-ws\\src' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "url": require.resolve("url/") }' - install 'url' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "url": false } ERROR in ./node\_modules/caver-js/packages/caver-ipfs/src/index.js 21:11-24 Module not found: Error: Can't resolve 'fs' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-ipfs\\src' ERROR in ./node\_modules/caver-js/packages/caver-klay/caver-klay-accounts/src/index.js 35:76-93 Module not found: Error: Can't resolve 'crypto' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-klay\\caver-klay-accounts\\src' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "crypto": require.resolve("crypto-browserify") }' - install 'crypto-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "crypto": false } ERROR in ./node\_modules/caver-js/packages/caver-utils/randomhex/crypto.js 19:0-34 Module not found: Error: Can't resolve 'crypto' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-utils\\randomhex' Did you mean './crypto'? Requests that should resolve in the current directory need to start with './'. Requests that start with a name are treated as module requests and resolve within module directories (node\_modules, C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules). If changing the source code is not an option there is also a resolve options called 'preferRelative' which tries to resolve these kind of requests in the current directory too. BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "crypto": require.resolve("crypto-browserify") }' - install 'crypto-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "crypto": false } ERROR in ./node\_modules/caver-js/packages/caver-wallet/src/keyring/keyringHelper.js 22:76-93 Module not found: Error: Can't resolve 'crypto' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\caver-js\\packages\\caver-wallet\\src\\keyring' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "crypto": require.resolve("crypto-browserify") }' - install 'crypto-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "crypto": false } ERROR in ./node\_modules/cipher-base/index.js 2:16-43 Module not found: Error: Can't resolve 'stream' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\cipher-base' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "stream": require.resolve("stream-browserify") }' - install 'stream-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "stream": false } ERROR in ./node\_modules/eth-lib/lib/bytes.js 5:193-227 Module not found: Error: Can't resolve 'crypto' in 'C:\\bpmg\\Gemhub\_project\\gemhub\\node\_modules\\eth-lib\\lib' BREAKING CHANGE: webpack \< 5 used to include polyfills for node.js core modules by default. This is no longer the case. Verify if you need this module and configure a polyfill for it. If you want to include a polyfill, you need to: - add a fallback 'resolve.fallback: { "crypto": require.resolve("crypto-browserify") }' - install 'crypto-browserify' If you don't want to include a polyfill, you can use an empty module like this: resolve.fallback: { "crypto": false }

이러한 에러가 나오는데 해결법은 다음과 같다.

node\_modules > react-scripts > config > webpack.config.js에서

```css
 resolve: {
      fallback: {
        http: require.resolve('stream-http'),
        https: require.resolve('https-browserify'),
        url: require.resolve('url/'),
        crypto: require.resolve('crypto-browserify'),
        fs: false,
        stream: require.resolve("stream-browserify"),
      },
```

resolve 안에 위 코드를 추가하면 해결된다

그리고 밑 코드는 kaikas와 react 연동한 코드이다.

Main.js

```jsx
import React, { useState, useEffect } from 'react';
import Caver from 'caver-js';

export const Main = () => {
  const [account, setAccount] = useState(null);

  const handleConnectKaikas = async () => {
    // Kaikas 지갑이 설치되어 있는지 확인합니다.
    if (window.klaytn && window.klaytn.isKaikas) {
      // Kaikas 지갑에서 계정을 선택하도록 유도합니다.
      const accounts = await window.klaytn.enable();
      setAccount(accounts[0]);
    } else {
      // Kaikas 지갑이 설치되어 있지 않다면, 설치를 유도합니다.
      window.alert('Kaikas 지갑을 설치해주세요!'); 
      window.location.href = 'https://chrome.google.com/webstore/detail/kaikas/jblndlipeogpafnldhgmapagcccfchpi';
    }
  };

  useEffect(() => {
    // 로컬노드에 연결합니다.
    const caver = new Caver('http://localhost:8551');

    // 계정을 가져옵니다.
    const getAccount = async () => {
      const accounts = await caver.klay.getAccounts();
      setAccount(accounts[0]);
    };
    getAccount();
  }, []);


  return (
    <div>
      <h1>카이카스 지갑연동하기</h1>
      {account ? (
        <p>현재 연결된 계정: {account}</p>
      ) : (
        <button onClick={handleConnectKaikas}>Kaikas 지갑 연결하기</button>
      )}
    </div>
  );
};
```

위에서 useEffect 안에서 const caver = new Caver('http://localhost:8551')은 단지 내 로컬에서 돌려보기 위함이다. 상황에 따라 저 코드를 바꿔야 된다.
