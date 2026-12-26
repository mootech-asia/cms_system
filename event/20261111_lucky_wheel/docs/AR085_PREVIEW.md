# AR-085 幸運轉盤 GUI V4 預覽接入
## 工單與範圍
中央／總監：原需求方向已核准；工程（GUI 接入）／工作分支 preview/ar085-gui-v4／承辦 Lucky Preview。依 AGENTS、CLAUDE、HANDOFF、ASSET_STANDARD、AR085 元件交付文檔之 game-ui-art、event-workflow、mobile-viewport 既有做法，優先實際元件槽、響應式、可變文案與既有狀態。共用技能庫專案本輪讀取尚未完成，不聲稱新技能驗收；原圖不改，無生圖／點數。
- 僅使用 `?gui=ar085-v4` 開啟，另存預覽紀錄；無參數遊戲原樣不變。
- 25 圖：18 個控制、常態/高階/再試獎品窗、節目單和共用元件；7 個 V4 獎品圖。新檔 ID IMG101–118 與 IMG201–207、原 SVG 保留。只有 CMS defaultContent 的已知 7 圖槽被映射，獎品名稱、機率、次數、轉盤指針、兔比、程式扇區順序及 game-center 的波特獎池無變。
- 首屏 Auto、Fast、Skip 54px；Fast 深／亮橘與顯示 ON/OFF；Shop 全排寬、預覽不導向商城；結果窗選用既有 glowTier 呈現級別，不新增獎項層級。普通頁無影響。
- 本分支不觸發 GitHub Pages：正式部署只接受 main，禁止把 preview 當正式版。用本機 HTTP 服務開 event/20261111_lucky_wheel/index.html?gui=ar085-v4，實機手機未測。
- 不修改共享文件、正式圖檔、獎池或玩法。待中央與使用者實機確認後再安排發布。
