# Christmas Star｜聖誕星願

新聖誕禮物樹模組，以 Lucky Wheel 的現役 H5 版型、資料與操作契約為基準。原活動保留。視覺方向已由使用者選定；本活動實際畫面與動作仍待使用者終審，功能與素材檢查不代表美術終審。

- 入口：`index.html`；各版 CMS：`christmas-star.html`。最大480px置中H5，公開EN／KO／TH，ZH僅內部預覽。
- 三層樹可掛 3–12 個禮物。新增時隨機選空鉤，移除時保留其他禮物的掛位；同分頁重整、換語言及外觀沿用掛位。獎項權重由後台設定。樹頂五角星的輪廓追光、五個尖端分別閃亮。三層燈帶流動、燈珠錯開明滅，舞台後景有隨風偏移的細雪。
- 待機以原版慢呼吸為主，五個兩秒循環後穿插一次招手、介紹樹或踏步，再接回呼吸。同一場活動中，一般抽獎依序輪替初版睜眼抬頭、原地跺腳與朝樹合掌三個期待動作，各順播一次。揭曉後側踏握拳歡呼、小跳和拍手按抽獎輪替。每次結算排入一次完整歡呼，結束後自然呼吸。
- 睜眼期待 IMG084–085、跺腳與合掌 IMG080–083 各 24 格，側踏歡呼 IMG079 為 16 格，均為 12 fps。沿用的慢呼吸為 24 fps。播放器在共同站姿切換，每段 600×750 RGBA。
- 木質結果吊牌由上方落下，兩條長繩延伸至舞台頂端；停在舞台左側，避開右前方放大角色。樹體置中並放大；批次分頁查看、收下，不使用全屏暗幕遮住角色。
- Shop位於主操作下方、跑馬燈上方，沿目前CMS版本前往商城並選中christmas_star。沒有增加購買與抽數連動。
- 25個新正式素材、沿用的共用／通用素材、圖示與音效依[素材清單](docs/ASSETS.md)列管。樹體保留多視圖原稿，沒有假GLB、靜音檔或佔位圖片。

規格與證據：[鎖規](docs/SPEC_LOCK.json)、[原版／新版對照](docs/BASELINE_COMPARISON.md)、[動作輸出](docs/MOTION_EXPORTS.json)、[功能與版型驗證](docs/VALIDATION.json)、[CMS／商城驗證](docs/CMS_VALIDATION.json)、[效能](docs/PERFORMANCE.json)、[聲音](docs/AUDIO_VALIDATION.json)、[正式站驗證](docs/LIVE_VALIDATION.json)。

在repo根目錄啟動靜態服務後驗證（Python腳本需Playwright；Chromium路徑沿現有環境）：

```sh
python3 -m http.server 3000
python3 scripts/verify-christmas-star.py
python3 scripts/verify-christmas-star-cms.py
python3 scripts/qa-christmas-star-performance.py
python3 tools/assets.py check
python3 scripts/event-assets.py check
node scripts/check-event-structure.cjs
```

獎項、10次與紀錄仍沿現有展示資料；正式後端資格、扣次、發獎與付款未串接。瀏覽器模擬不代表實體手機驗證。原稿不進入Pages部署包。
