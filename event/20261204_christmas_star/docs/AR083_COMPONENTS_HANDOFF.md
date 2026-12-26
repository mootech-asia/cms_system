# AR-083 聖誕星願｜獨立 GUI 元件交接
熊隊長已認可 V1 視覺方向。先 fetch 最新 CMS art/gui-2026；不 force push，不覆蓋正式檔。
48 張候選獨立元件＋5 原生透明母圖＋兩張審稿圖及 QA/提示詞已放 event/20261204_christmas_star/assets/source/gui_v2/。詳細用途、尺寸、語意和原程式對應請讀 AR083_COMPONENTS_README_v1.md 與 DESIGN_SYSTEM.md 第 8 節。
- 保護原始聖誕樹、角色、Logo、十二禮物點位、抽獎機率與正式聲音；只改視覺。七款獎品使用本活動獨立檔，禁止動其他活動共用圖。
- 先做預覽分支，按需縮圖/WebP、9-slice。控制文字全部程式排。保留左側雙繩吊牌及角色動作、實際點擊區與流程。
- Chrome 320/390/桌機，EN/KO/TH 與適用語系；遊戲測試只能用測試資料，不花真實抽獎資源；提供同頁前後實機截圖，使用者確認後才上正式版。
- GPT ImageGen 真透明母圖；Pillow/NumPy/SciPy 技術切圖與狀態衍生；未用付費第三方服務。原稿檢查通過但沒有實機測試。