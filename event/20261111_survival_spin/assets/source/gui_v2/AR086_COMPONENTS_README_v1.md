# AR-086 生存轉盤｜獨立 GUI 元件 v1
熊隊長於 2026-12-26 認可 V1 三頁方向。本批交 54 張 2x 透明 PNG（含原核准 Fast 兩態的候選同尺寸衍生）＋5 原生透明母圖。保留原有轉盤七扇區、輪框、指針、中心座標、原粉綠階梯舞台、Logo、角色、獎品圖、玩法、資料及音效，不改程式、正式圖檔或發布。
 
## 檔案索引
- components/ar086-v1/：54 PNG，無文字數字；ar086_native_components_v1/：5 原生透明母圖。
- AR086_COMPONENTS_REVIEW_v1.png：全套元件；AR086_CONTROLS_SCALE_QA_v1.png：390/320 靜態控制比例與24/44px 縮小檢查；AR086_RESULT_QA_v1.png：一般/再一次/大獎票根示意。圖中的舊獎品 SVG、數字、文字只作 QA，不能當 runtime 圖。
- AR086_COMPONENTS_METRICS_v1.json：尺寸、透明邊及建議九切（top/right/bottom/left）；AR086_COMPONENTS_QA_v1.json：RGBA、狀態 alpha、SHA256、中心對比及原 Fast 兩張來源 SHA。
- AR086_COMPONENTS_PROMPTS_v1.json：真實提示詞。GPT ImageGen 原生母圖、Pillow/NumPy/SciPy 技術切圖、三態色差、保留 Fast 原始圓頭的九切；無外部付費服務。
 
## Claude 接入建議（只預覽）
- #btnSpin 的 button_spin_* 200×200 色彩新候選，輪盤原中心與按鈕座標、原盤七獎截角、七個扇區角度(360/7)、內容及指針不變。圓鍵文字程式疊；Spin 為全頁主操作。
- #btnAutoSpin/#btnSkipSpin → button_auto_*／button_skip_*；Fast #btnQuick 沿用原核准 survival_spin_IMG037_btn-quick.webp / survival_spin_IMG038_btn-quick-on.webp，本批 fast_off/on_normal/pressed/disabled 是以原檔像素技術九切規整同尺寸的候選衍生，並非重新生成，原圖不覆蓋。可優先直接沿用原圖＋CSS 狀態；Fast OFF 深綠底中央白字樣本只有4.27:1，使用黑或極深墨色字／可辨深描邊改善（不改原圖）；ON 淺綠用深字。保持原語意與 aria-pressed。
- #btnShop → button_shop_* 與上方 Auto/Fast/Skip 整排等寬，三顆各等寬；四者可見高度 54 CSS px，九切中心拉伸，保留圓頭，Shop 僅降低亮度而非縮尺寸。控制正常／按下／停用同外形；主次清楚。
- #resultModal → ticket_win/retry/grand，600×760 同尺寸，可辨三種語意。依現有 isLose 或明確既有大獎訊號選擇，不新增大獎門檻、機率、計數或領取；所有結果名稱、獎品、數值與 header 由現有程式疊排。上方深色標題欄、中央米白紙、底部已有無字 CTA 槽；實際確認/領取使用透明互動層／獨立 button_collect_* 貼齊槽位，勿重疊成雙框，不負責領取邏輯。ticket_general 只給現有通用視窗，不新增功能。
- #floors 使用 floor_ticket 與 staircase icon；只在現有 Game Center 模式樓層功能啟用。原 floorSize=10 不改；樓層字/數字程式排；progress housing/fill 只在現有資料要求的進度顯示（不得憑素材新建玩法）。#chances 使用 spins_left_ticket。規則／獎品共用 rules_records_ticket 九切與 section_heading；stage_section_divider 只是既有區段分隔備選，不替換正式場景。
- 24px 圖示自檢可認；音量、靜音、關閉、上、前後控制使用 icon_* 三態，原 44px 以上觸控與 aria / focus 保留；無字素材適用 EN/KO/TH 及 Games 的 zh/ja，泰文長字預留至少30%。原守衛不延伸至任何新圖、沒有外部影集識別。守衛 AR-100 已有 10 段近／遠候選，來源 CMS art/ar100-guard-model 23d7fb80b3766caa2cb88906cff48db7b9869588 的 event/shared/hosts/source/guard/final-review-v2；若另有最新已認可版本則以其 manifest 為準，獨立預覽接入不再扣點，角色尺度/腳底、事件動畫、2D fallback、視角保持。
 
## QA
54 張 PNG 皆 RGBA、alpha 安全邊≥10px，正常/按下/停用三態 alpha 完全一致。三款獎票版型靜態對照不代表實際獎池；原 3 種獎品圖只取樣示意。390/320 控制列相同可見高54px（靜態尺寸）和 24/44px 圖示，中心樣本對比詳 QA JSON。不是完整 WCAG、真機或功能驗證。
Claude 預覽應以測試資料（不可觸發正式獎池或消耗真實資源）檢查短 320/390 與桌機、多語和焦點，原 9→10→11 次樓層變化、正常/快速/自動/略過、單抽批次、三種視窗/領取/重試/停用/零次，原七扇區與結果一致；CMS 與 Games 獎池、紀錄、資料入口分開。先驗候選圖與角色動態，使用者確認才發布。
