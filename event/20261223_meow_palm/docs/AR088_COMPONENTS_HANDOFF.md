# AR-088 Claude 接入交接｜喵來神掌 V1
**已通過設計方向，素材待接入與實機驗收，非已上線。**
來源：CMS art/gui-2026，event/20261223_meow_palm/source/images/meow_palm_SRC069_gui_v2/；獨立 PNG components/ar088-v1/，AR088_COMPONENTS_METRICS_v1.json、QA、REVIEW、PROMPTS 與五份母圖。先 fetch 最新 CMS，原檔不覆蓋、不 force push。不改機率、玩法、錢包、價格與資料模型。
1. 先讀 Games AR-091、AR-088 及 CMS 本款 DESIGN_SYSTEM.md。原 01 投幣 History 入口弱化；02 選場和03戰鬥的原圖、HUD、模型、準心、招式、模式、光影水流森林、操作方式不動。保持 IMG108 records-full 完整機台與原獎盃主角／五導覽。 
2. #paused .mp-panel 套 modal_panel（九宮格），#pauseTitle 用 modal_title，#resume 主鍵、#quit 次鍵，保留 #pauseNotice 和 #soundRow；設定列用 setting_row。保持原聲音鍵切換／使用者原音，不創造暫停 X。設定頁 #calmSwitch 仍是原 DOM role=switch，aria-checked、原 ON/OFF 字與偏好持久化都保留。settings_panel 為既有容器皮膚，不新增視窗。
3. assets/js/menu.js history()：.mp-kinds 三籤原 Rounds/Badges/CREDIT；保留 aria-pressed、可見非色彩辨識的選中標示；.mp-reset 安靜鍵，.mp-field Stage、Round no.、From/To；type=date 的原生 picker、焦點、鍵盤、日曆原功能保持，別把 input 做圖片或雙日曆圖示。CREDIT 分頁原本只有日期，保持。箭頭可換獨立 glyph，原 DOM aria label、data-filter、submit/search debounce 不變。
4. results() 只有 s==='done' 且 found.total===0 的 history.empty 顯示空票根機。history.nothing、loading、failed 保留原訊息與 retry，不能隱藏錯誤、覆蓋結果或放假數據。.mp-row 套計分條底板，保留 stage、no、日期、真實 score、實際徽章/credit、分頁、detail；不新增假進度條。#recordsBack 原返回 Cabinet/明細返回功能不變。
5. 三態使用 metrics、same alpha；長標籤允許換行或增高，44×44 CSS px 命中範圍（主鍵56 px優先），正文14px、鍵16px、對比4.5:1。不硬拉框角，保留原 DS 字體及安全區。glyph 可用原 DOM SVG 優先，close 僅有同功能既存控制，原音效頁 2 張 IMG032/033 參考不替代現有實作。
6. 先獨立 opt-in GUI 預覽，Chrome 驗 390/320、短屏、四語 zh/en/ko/th（實際可用 locale），實際開局暫停續玩退出、音效切換、設定、紀錄真空/有紀錄/篩選空/失敗重試、信用分頁/明細/返回，確認不增扣幣、不影響原遊戲。另附真實手機實測與同頁對照，熊隊長認可後再正式上線。
本批：GPT ImageGen＋裁切/alpha QA；40 PNG（含既有原圖參考2張）、5原生、圖表與提示詞；未改任何程式、未測實際執行／真機、未部署、無額外點數。 
