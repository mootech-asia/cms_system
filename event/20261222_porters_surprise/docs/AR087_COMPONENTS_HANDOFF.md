# AR-087 狗狗波特的驚喜｜獨立 GUI 交接
先 fetch CMS art/gui-2026 最新，非正式預覽，不 force push、不覆蓋正式檔。
- 49 PNG、5 原生透明母圖、總覽、390/320 靜態及 24/44 圖示 QA、提示詞、尺寸/九切已在 event/20261222_porters_surprise/assets/source/gui_v2/。先讀 AR087_COMPONENTS_README_v1.md 與 DESIGN_SYSTEM.md 第8節。
- 保留真3D波特、嘴部與已有動作、夜園、七泡、原Logo、藍 #one／橘 #all、Walk、BB-30 零次奶油金邊視窗及既有音效、獎品/資格/保底/數字。不能重畫或變更。原 IMG035 圖集及原 DOM SVG 不覆蓋；所有文字由程式。
- 收藏簿 #book 保留兩頁/空態/20筆/日期/展開滾動；底部三個新項圈吊牌保持原圖示及作用；tickets 非互動。散步指示牌只放現有提示區，真3D金爪與 glint 深度保留，沒有目標不顯方向。獎牌只有真正揭曉後顯示，依原獎品語意（大獎星券），不可提前預測、改計數或排序原結果。
- 依現行 web-preview.py 生產流程實際生成 index.html 內嵌載入表；勿只改 config。採活動專屬預覽、Chrome 320/390/桌機短屏、EN/KO/TH/ZH、7泡單/全開、Skip、最高獎展示、散步/挖寶/回程、無目標、空/20筆、零次原框、靜音與 reduced motion。使用測試資料，不消耗正式資源。保留原模型、角色動作、庭園動態與載入故障退回策略。回傳實機圖/網址，使用者確認後才正式發布。
- GPT ImageGen 原生母圖、Pillow/NumPy/SciPy 技術切圖、Inkscape 原 DOM SVG glyph 轉圖；無外部付費服務，沒有實機驗收。