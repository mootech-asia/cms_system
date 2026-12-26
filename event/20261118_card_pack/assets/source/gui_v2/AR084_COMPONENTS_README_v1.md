# AR-084 魔幻卡包｜獨立 GUI 元件 v1
熊隊長於 2026-12-26 認可 V1 三頁升級方向；本批交 48 張 2x 真透明無字 PNG、5 張原生透明母圖，全部為獨立候選素材。不改卡包材質、兔比、既有字標、獎項、星數、機率、扣次、撕包手勢或正式圖檔。未部署。
 
## 檔案索引
- components/ar084-v1/：48 個 PNG；ar084_native_components_v1/：5 原生母圖。
- AR084_COMPONENTS_REVIEW_v1.png：全部元件；AR084_TEN_REVEAL_SCALE_QA_v1.png：390/320 靜態十連檢查；AR084_SMALL_SCALE_QA_v1.png：24/44px 控制與四階卡框。
- AR084_COMPONENTS_METRICS_v1.json：畫布、alpha 邊界、九切建議（top/right/bottom/left）；AR084_COMPONENTS_QA_v1.json：SHA256、透明與三態驗證。AR084_TEN_REVEAL_LAYOUT_v1.json：1大9小的版型建議及 10 個既有樣本結果語意。
- AR084_COMPONENTS_PROMPTS_v1.json：實際提示詞。GPT ImageGen 原生母圖，Pillow/NumPy/SciPy 切圖與狀態衍生。三款既有共用獎品 SVG 僅用於審稿圖，不重做或替換獎品；沒有外部付費生成。
 
## Claude 接入（先預覽）
- `reward_frame_common/rare/epic/legendary`：600×900 四階透明框，銀/藍/紫/金（共同尺寸與外部對齊），中央真透明。 `reward_face_background` 獨立宇宙牌面；`reward_front_*` 是兩層合成無字備選，按現有引擎需要選其一，勿重複套背景/框。 `reward_back` 只用獎卡翻面，禁止改 512×768 卡包貼圖、封邊或隱藏卡包。保留原獎項圖示、名稱、星數、獎勵資料、稀有度，標籤+星數表示非僅顏色。無明確 rarity 的 retry 安靜顯示既有語意，不自創獎項。
- `reveal_stage_side_left/right`、`reveal_stage_sides`（同兩側合成備選，二選一）、`reveal_halo`：只給揭曉畫面裝飾，透明開孔。保持 #reveal/#revealCard/#revealGrid/#btnReveal/#btnRevealAll 真實 DOM 及狀態。十連按既有結果完成揭曉後，資料不變，展示層選第一個最高階結果做上方大卡；剩下原順序3×3。恰好十個索引各顯示一次，不改原 RNG、不重新抽取或排序資料來源，不重複領取。短視窗可捲動，Collect 確保可達；禁止壓縮字至難辨。示意尺寸參照 layout JSON，須在實際 Chrome 測。
- `button_primary_*` 對應開包 / Open 10 / Collect 等既有主操作；`button_secondary_*` 對應既有 Shop、Back、Skip 等次要，三態 alpha 同位置。 `pick_hint_plate` 搭配獨立 icon_tap 放選中卡包下緣 #pickHint，不進入中心角色區；`packs_left_plate` 對應 #chances，數字由程式排。
- `folio_panel`、`folio_heading` 用於規則和紀錄星圖冊，深空底中央安靜；`modal_panel` 一般既有視窗；`tab_*` 僅在既有分頁用；`icon_step_medallion` 規則數字程式排。左右箭頭、關閉、上方、喇叭開關分別 `icon_previous/next/close/up/sound_on/sound_off_*`，維持原 aria / keyboard 操作。可見控制 36px，點擊區≥44 CSS px、主鍵≥56px。多語字級預留30%，不要蓋住寶石／飾紋。
- AR-084 只此主題：不要修改 shared/unbox-3d 共用預設，利用主題專屬覆寫和選擇器。6個可見卡包維持原舞台、20個環形軌道配置及原選擇／撕包／翻卡時序，卡包與兔比原美術不重繪。使用者新增交接要求：兔比與聖誕女孩的完成 3D 模型也交接給 Claude，以模型製作對話的最終已認可交付及 manifest 為準，不拿舊代表樣或 4K 原始高模當正式檔，不重新扣 Tripo 點。主題模型展示可獨立開關並保持正式遊戲原功能與既有 2D fallback；等所有預覽及角色動作認可才替換。
 
## 自檢及驗收
48 PNG 全 RGBA，透明安全邊 ≥10px，按鈕與圓角控制三態 alpha 完全一致，四卡框中央與十連舞台中央透明。四階卡框有不同材質及角飾，文字、名次、星數仍由 runtime；真實遊戲資料未改。靜態 QA 390/320 顯示總共十個原 V1 樣本索引（5×50 Points、2×3 Free Spins、1×20 Coins、2×Try Again），沒有另抽、轉換機率或領取。這不是實機。Claude 接入後需在 Chrome 測 320/390/桌機及 EN/KO/TH、適用其他語系，短視窗/安全區與原拖轉/選包/撕包/取消/開10/翻卡/領取/真停用/重試（使用測試資料而非正式獎池），驗證最高稀有度、同階排序穩定、所有結果恰好一次、按鍵/文字安全，並回歸使用共用引擎的其他兩款活動。實體手機尚未測。待熊隊長認可正式上線。
