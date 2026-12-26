# AR-089 沙漠寶箱｜V1 核准後獨立元件
2026-12-26，熊隊長認可三頁 V1（CMS 292cc02a5a965dc00d72292610bb0c403ff4b13b）。依 AR-089／AR-091 及現役 DS-01，保留正式 Logo、神燈精靈原造型、六箱環形、金箱及開蓋手勢。原獎品 SVG、稀有度、掉落、次數、價格、原音與資料邏輯全部保持。非正式上線。
- 45 張獨立 RGBA PNG（含現有 IMG017 主鍵三態衍生、IMG020 機會牌參考及既有 tap SVG 參考），6 張透明 ImageGen 原生圖，逐檔 metrics/alpha/九宮格/SHA256、原生提示詞及三張審稿/QA。
- 四級 plinth/caption：common #C99A4F、rare #2BB5A7、epic #C2334D、legendary #FFD36B；對應金棕、青綠、紅、暖金。另有非稀有度的 retry 中性底座、空 caption；沒有光或假獎品。四級獨立 Screen 透光層僅在該實際獎品已揭曉時使用，不覆蓋標籤/內容；不是新獎率或新級別。
- vault_alcove、vault_alcove_closed、vault_header、vault_floor 作可重複寶庫模組；vault_10_backplate 專供 exact 10 格（三欄四列、後兩格封閉裝飾）固定比例，非整頁截圖。其餘數量優先模組化，實際 DOM 只渲染真獎品。閉門非可點擊、非獎品；不要建立假 li。單獎同樣保留實際揭曉順序與領取。
- 規則與紀錄採紙/砂岩邊框，原三條規則與 My Prizes 保留，不造假紀錄，未得獎、Try Again 與沒有紀錄分開。不改舊中獎條件。原語言 EN/KO/TH 及內部 zh 維持。日期/跑馬燈隱去只在新外觀預覽依共通規則作。
- 提示標籤移至原日期牌空間，避開精靈腰帶/煙尾及金箱，保留原 tap glyph 與程式文案、原點擊/滑動。如有長字，放入兩行不遮主角。原 IMG017 主鍵為整塊原圖縮放（660×198可見，680×218含透明邊），Shop Now/Open/Collect 同寬同高，同一資產不另製主鍵。原商城 SVG 購物車保留，不動商城路由。
- PNG 最低10px alpha 外緣、圖示192×192、主次/左右/上/關閉三態同幾何；可伸展部件讀 metrics T/R/B/L，含透明邊距，保持圖案不拉形，中央寶石型主次鍵固定比例。若某語系需要多行，允許布局增加高度，不擠縮文字。正文≥14px、鍵≥16px、44px以上熱區，30%語系餘裕。
- GPT ImageGen 透明母圖、Pillow/NumPy/Scipy 裁切、按下/停用狀態製作、Inkscape 將原SVG渲染作 QA；依 event-workflow、game-ui-art、mobile-viewport。QA 為靜態 320/390 畫面、24/44 px 圖示、alpha 和 SHA。沒有實跑、真機驗收、程式變更、覆蓋 runtime 或額外點數。
