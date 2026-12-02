# Sweet Kingdom Drop — Rainbow Festival

糖果王國彩虹慶典。沿用 `20261118_card_pack` 的環形選包、撕封、單包／批次開啟、翻卡、紀錄、音效與共用控制鍵；只建立獨立活動，不替換原活動或其他 CMS 入口。

- 入口：`index.html`；獨立存檔鍵 `event_20261202_sweet_kingdom`。
- 規格基準：[SPEC_LOCK.md](docs/SPEC_LOCK.md)／[SPEC_LOCK.json](docs/SPEC_LOCK.json)。尺寸、透明與原活動位置不可隨生圖改動。
- 素材登錄：[ASSETS.md](docs/ASSETS.md)；輸出來源：[LOCKED_EXPORTS.json](docs/LOCKED_EXPORTS.json)。
- 人物／品牌概念已在對話認可；本次實際套圖仍待使用者視覺驗收，不把路徑或功能檢查當成終審。
- Logo 為固定品牌名稱；en／ko／th 共用同一個 690×240 透明品牌圖，沒有額外的活動名稱框；介面與無障礙文案仍在 config／i18n 分語系。
- 原版撕包音效直接引用原活動；上／下緣以粉紅、湖水藍、金色 512×64 專屬封邊跟隨三款包面；共用輔助鍵不複製。其他音效來自使用者提供的 Drive WAV，見 [AUDIO_MAP.json](docs/AUDIO_MAP.json)。
- `EVENT_CONTENT`／`EVENT_RESOLVE` 後端契約不變。目前獎項、日期、20 次開包與紀錄為本機 mock；不顯示假得獎跑馬燈。正式資格、扣次數、發獎及商城 SKU 尚未串接。
- Shop 目前前往既有卡包商城方案，不宣稱新增 SKU 或購買／活動次數連動。

## 驗證

```sh
python3 scripts/check-sweet-specs.py
python3 scripts/event-assets.py check
python3 tools/assets.py check
node scripts/check-event-structure.cjs
CHECK_BASE=http://127.0.0.1:3000 node scripts/verify-sweet-kingdom.cjs
```

原稿不加入首屏；既有 `scripts/stage-pages.py` 排除 `source/`。驗證截圖與臨時報告保留在工作區，沒有另建預覽頁或測試圖片目錄。
