# AR-087 狗狗波特的驚喜｜獨立 GUI 元件 V1
熊隊長 2026-12-26 認可四頁升級方向。本批交 49 張 2x 真透明獨立 PNG、5 張原生透明母圖。保留波特真 3D 模型、七泡、庭園、原字標、藍色開一顆／橘色全開、Walk、BB-30 次數用完奶油金邊對話框、原庭園腳印/深度/挖寶光、原獎項與計數／音效，不修改正式檔、程式或發布。
 
## 檔案
- components/ar087-v1/：49 個 PNG，透明邊≥10px，無文字數字；ar087_native_components_v1/：5張原生透明母圖。
- AR087_COMPONENTS_REVIEW_v1.png：元件總覽；AR087_SCALE_QA_v1.png：390/320px 收藏簿、散步與揭曉靜態；AR087_SMALL_UI_QA_v1.png：三個項圈吊牌與24/44px控制圖示。
- AR087_COMPONENTS_METRICS_v1.json：尺寸、alpha、九切（top/right/bottom/left）；AR087_COMPONENTS_QA_v1.json：SHA256、RGBA、三態 alpha 一致、空狀態花環真透明中心、原獎品圖集 SHA。
- AR087_COMPONENTS_PROMPTS_v1.json：提示詞。GPT ImageGen 原生透明母圖；Pillow/NumPy/SciPy 技術切圖與狀態；原 DOM 3 個 SVG glyph 由 Inkscape 光柵化，元件可沿用原向量。原 IMG035 獎品只用在審稿圖，不重畫獎品或加入新獎品。無付費外部服務。
 
## Claude 接入建議（先預覽）
- #book 收藏簿：book_cover（可作既有入口的裝飾替換，不新增封面操作）、book_page（奶油紙與夜色皮革、左書脊）、book_heading_plaque、book_empty_wreath（真的透明中心，原 IMG035 idx2 黃禮物疊在上面）。保留 #content 原 scroll、rules/history 原兩頁、20筆、原時間與獎品列、details 展開及關閉。紙頁四角只在外緣，中間文字用 #222e4b；避免內容碰花飾，長多語可捲動。瞭解 empty state 沒有獎品，不能顯示假獎。BB-30 的原零次框、汗滴、四語句子不動；generic_panel 僅其他既有視窗備選。
- #rules、#tickets、#history 三個項圈吊牌使用 footer_tag_* 共享無字底，或已附原 SVG glyph 的 footer_rules/history/tickets 版本；不要重複疊兩次圖示。glyph_* 提供獨立圖示（原 DOM SVG 僅光柵化）。tickets 為資訊顯示非新增按鈕。輸出可見尺寸 232×92，實際 hit area ≥44 CSS px；原文字/數字保留，預留30%語系寬度。關閉使用 icon_close_*，其他 common icon_* 只套用現有控制，不增功能；原音效開關已核准時優先留用。
- walk_instruction_sign 放 #stroll 的既有頂端提示區，show 文案以實際狀態（無秘密泡泡時「No hidden bubbles yet」）為準；walk_return_plaque 和 walk_paw_icon 是原回程提示層裝飾，真 3D 金爪回程 hit point 不變。treasure_direction_arrow 只能在真實隱藏寶物已解鎖且存在目標時配真資料顯示，不是新 3D marker，不重新計算方向、不可假造引導。保留原 AR-069 挖寶閃光 atlas、真實 3D depth test、十處位置、3次上限與50抽保底／資格。
- reward_reveal_ordinary/grand 同寬同高，左圓形勳章內疊原 IMG035 對應獎品 icon，右側由程式排獎名／實際稀有度，不提前預測抽獎。按已經揭曉的真實獎項語意，只有現有票券大獎才用 grand；其他普通。最高稀有獎只有在真正揭曉後才可突出，原快照結算、全開七個、Skip 時序、紀錄與扣次不變。
- button_primary_aux / secondary_aux 三態為其他既有輔助操作備選；不能覆蓋已認可藍色 #one、橘色 #all 或 BB-30。nav_divider_plaque 為現有小標裝飾，不能新增頁籤／入口。
- 此遊戲的真正資產入口是已生成 index.html 內嵌載入表及 web-preview.py 工作流程，不能只改 config.js 便宣稱已接入。用現有 pipeline、版本化候選檔案，保留原模型分片、mouth、聲音與動作、七星泡泡、庭園光線、箭頭深度和角色接地。不要改全站共用。
 
## QA／驗收
49 PNG RGBA、透明邊≥10px、三態 alpha 一致；空狀態花環中心透明；原 9 格獎品圖集未動。390/320px、24/44px是靜態排版檢查，非實機或抽獎。先用 Chrome 320/390/桌機/短屏/EN/KO/TH/ZH-Hant 测試資料驗：7泡單/全開、Skip、最高稀有揭曉時間、空/20筆記錄及展開捲動、走路/回程/挖寶/無目標不顯假箭頭、零次原 BB-30、重試、靜音/Reduced motion、原模型及場景不被蓋、慢網路 fallback。不得消耗正式資源、改機率、數值或存檔。供熊隊長實機畫面認可後再正式上線。
