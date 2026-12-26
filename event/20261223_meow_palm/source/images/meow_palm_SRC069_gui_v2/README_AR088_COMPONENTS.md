# AR-088 喵來神掌｜V1 核准後獨立元件
2026-12-26 熊隊長認可 V1，原視覺參考 CMS f1408a698f92c54ff1844956e5477d572ee95f88、需求單 Games docs/art-requests/gui-2026/AR-088_meow-palm.md。
- 40 張獨立 RGBA PNG：38 新元件（含狀態衍生）＋2 既有聲音按鈕原圖參考；5 張 ImageGen 原生圖；審稿、390/320 px 與 24/44 px 靜態 QA、逐檔尺寸/透明/九宮格及 SHA256、五份提示詞（JSON）。
- 機台紅漆、深藍織紋和細金屬線，沿用 DS-01 主色 #B3201C、#0D1732、#F5BD33、#FFF8DF。以核准的第04及05頁為準。01 僅 History 入口使用安靜次要鍵，不改其餘；02、03 完全不動。
- 主次／安靜鍵、分頁、紀錄輸入及日期、計分紀錄底、空狀態、暫停／設定面板、關閉與裝飾 glyph、設定開關。文字、分數、日期、狀態由程式排；資料值不能烘圖。所有獨立圖 alpha 外緣至少10 px、圖示192×192，其他均2×目標。九宮格以 metrics 的 T/R/B/L 為原始 PNG 像素，縮放時保持外框；元件需留30%多語空間。
- 原始聲音鍵 IMG032/033 只提供等比化參考，原 SVG/按鈕及音訊行為保持。寶箱、招式鍵、mode、角色、準心、機台、導航、原始角色與3D場景都不重畫。
- 設定切換沿用原 role=switch 並以 aria-checked、原 ON/OFF 字、滑塊位置呈現，不增減功能。新 close 只供既有關閉鍵（暫停未有 close，不加）。
- 不得用空狀態遮蓋 loading、failed、篩選無結果等不同狀態；原 records 搜尋、局號、真實局結果、分頁、credit/badges 資料邏輯全部留著。記錄計分條只用實際紀錄資料，不新增進度值。score track 僅供既有分數區（若無實際語義不採用）。
- 製作：GPT ImageGen 透明母圖、Pillow/NumPy/Scipy α 分離、裁切和同幾何狀態衍生；依 event-workflow、game-ui-art、mobile-viewport 與 AR-091。無額外付費點數。原圖及 QA 均本目錄。未改程式／未覆蓋舊圖／未部署。
- QA 僅靜態預覽與各檔 alpha、對齊尺寸、SHA256。非實際 Chrome 操作或真機驗收。Claude 後續須確認實際 selector/cascade、四語日期控制、320/390與短屏、鍵盤可用、按鈕44px命中範圍、按鈕文字16px與正文14px、4.5:1對比。
