# AR-083 聖誕星願｜獨立 GUI 元件 v1
2026-12-26 熊隊長認可 V1 三頁方向後製作。48 張透明 PNG、5 張原生母圖，全部是候選原稿，不改程式、正式檔、樹、女孩、12 顆禮物位置、Logo、機率、獎池、次數、價格或流程。未部署。
 
## 交付索引
- `components/ar083-v1/`：48 個 PNG，統一 2x 輸出、四邊留 10px 透明，圖上無可變文字數字；`ar083_native_components_v1/`：5 個原生透明母圖。
- `AR083_COMPONENTS_REVIEW_v1.png`：按鈕、吊牌、抽次牌、紙卷、獎品與控制鍵總覽。 `AR083_COMPONENTS_SCALE_QA_v1.png`：390/320 px 靜態比例及 24px 圖示檢查，不是實機。
- `AR083_COMPONENTS_METRICS_v1.json`：尺寸、alpha 邊界、建議九切（top/right/bottom/left）；`AR083_COMPONENTS_QA_v1.json`：像素校驗、SHA-256、中央色彩對比樣本；`AR083_COMPONENTS_PROMPTS_v1.json`：真實提示詞與參考。
- GPT ImageGen（原生透明素材）、Pillow / NumPy / SciPy 技術切圖、邊緣清理與按下/停用亮度衍生。不使用付費第三方服務。
 
## Claude 接入建議（先預覽，不直接發布）
- #btnSpin → `button_draw_*` 主按鈕，#btnAutoSpin / #btnShop → `button_secondary_*`；#btnSkipSpin → `button_skip_*`，結果 Collect 用 `button_collect_*`。狀態 normal/pressed/disabled 同尺寸同 alpha，所有文字由程式原位渲染；Shop 保留原有購物 glyph。只有 DRAW 主鍵突出，三顆次鍵仍保留、可點範圍 ≥44px。金色飾紋不得被文字遮住，長語言可增寬／換行不縮字。
- `draws_left_plate` 疊 `.ev-chances`，#chances 數字保留既有值與事件更新；`gift_number_medallion` 只套既有 .cs-gift-number，仍保持 12 禮物中心與點擊位置、不加獎品名；一樣的字級/色彩語意。
- `hanging_reward_ordinary/grand` 等大小、底座對齊，兩條 `hanging_rope` 左右獨立由現有舞台上緣掛下（重複平鋪最中段）；結果由 `.ev-modal` 現有位置呈現，在舞台左側、不可遮臉/手及主要禮物。不可變全螢幕彈窗。上方大蝴蝶結高度約200原圖px，標題從 y≥220 開始。獎品圖依類型選，數值和獎名原樣排版，大獎由現有語意判斷（不能自創機率或門檻），批次換頁仍用既有 #btnPrev/#btnNext。現有領取流程不變。
- `section_heading_ribbon` 規則／獎品框標題共用；`rules_records_parchment` 同一九切紙卷框，內層文字深褐，底層保留翡翠綠舞台主題；空紀錄與錯誤維持既有文案和功能。`modal_parchment` 只用於既有非結果視窗；`tab_*` 是既有控制若需要才套，不新增頁籤。
- 獎品七類使用 `prize_cash/free_spin/deposit_bonus/points/coins/mystery_gift/retry`；已依 config.js 七個舊共用圖示語意映射（12 種項目重複使用七圖）。只供本遊戲，不能修改其他活動共用圖示或獎池。
- `icon_sound_on/off`、`icon_close`、`icon_up`、`icon_previous/next`：三態紅絨/金邊/象牙 glyph，原有 aria、點擊和鍵盤功能要保留。有效圖示36 CSS px（24px仍可辨），44px 以上點擊區。不得新增功能。
- 舞台主角、12 顆禮物、三語字標、樹燈、角色動作與底圖完全不變。共通只取消已定案的語言/日期/跑馬燈畫面，實際邏輯由 Claude 按最新需求處理，不由素材強制改動。
 
## 自檢與驗收
全圖 48 RGBA、有效 alpha 邊距至少 10px，按鈕及圓形圖示三態 alpha 逐像素相同；7 獎項語意和原 config 對應。中心樣本色對比（象牙字配按鈕、深褐字配紙卷）均 ≥9.77:1，非實際瀏覽器完整文字區的 WCAG 測試。320/390px 靜態僅檢閱素材縮小、留白及主要層級；須在 Chrome 真正接入後測 320/390/桌機、EN/KO/TH 及適用語言、單抽/批次/skip/領取/歸零/再一輪的測試資料（勿觸發正式獎池或消耗真實資源）、靜音/焦點、12 禮物原錨點、結果牌不遮臉。實體手機另驗，使用者確認後才上正式版。
