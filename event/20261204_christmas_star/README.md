# Christmas Star｜聖誕星願

新聖誕禮物樹模組，以 Lucky Wheel 的現役 H5 版型、資料與操作契約為基準。原活動保留。視覺方向已由使用者選定；本活動實際畫面與動作仍待使用者終審，功能與素材檢查不代表美術終審。

- 入口：`index.html`；各版 CMS：`christmas-star.html`。最大480px置中H5，公開EN／KO／TH，ZH僅內部預覽。
- 三層樹、獎項禮物與LED分層；依3–12個獎項配置掛點。點禮物可查看完整獎名。移除數量選單，主按鈕單抽；Auto依剩餘次數最多十連抽，保留Auto、Skip、紀錄、零次數與空資料。
- 角色3待機＋期待＋3中獎，共7段；每段6關鍵姿勢＋高解析共用角色紋理，以全身DIS光流形成24幀／12fps／2000ms。600×750 RGBA PNG序列為權威，網頁以WebP圖集播放，在循環邊界切換，首尾共用同一無損基準。未中採歪頭再試一次，不播成功表演。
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
