# AR-086 生存轉盤｜獨立 GUI 與守衛模型接入
先 fetch CMS art/gui-2026 最新，非正式預覽、不 force push、不覆蓋舊正式圖檔。
- 54 PNG、5 原生透明母圖、總覽、320/390控制、三款票根 QA、提示詞、尺寸與九切已於 event/20261111_survival_spin/assets/source/gui_v2/；接入規格讀 AR086_COMPONENTS_README_v1.md 與 DESIGN_SYSTEM.md 第8節。
- 保留原粉綠樓梯舞台、原七扇區的角度/指針/輪框/獎品/中心和 Logo。票根三款依現有獎品語意，不改獎池。Fast 原核准 IMG037/038 不重畫，Auto/Fast/Skip 等寬54 CSS px 高，Shop 與整排等寬同高，亮度降階。
- AR-100 守衛的近/遠模型＋十動畫候選在 art/ar100-guard-model 23d7fb80b3766caa2cb88906cff48db7b9869588 的 event/shared/hosts/source/guard/final-review-v2。若模型工作已有更新，先讀最新核准 manifest；不重生成、不扣點。維持原演出、角色原錨點及 fallback，只替換核准模型；皮膚與場景不改、不新增識別符號。
- 以測試資料在 Chrome 320/390/桌機做兩版對照、EN/KO/TH/適用 zh/ja、短屏及可讀性、單抽/批次/快慢/略過、9→10→11 既有樓層、不同獎票、領取、零次及焦點；守衛需真實動作與效能預覽。不消耗真實資源或觸發正式獎池。CMS 與遊戲中心獎池/紀錄不同，不混用資料。提供實機圖、模型動作短片及預覽網址，熊隊長確認後才上正式版。
- 工具 GPT ImageGen 原生透明母圖、Pillow/NumPy/SciPy 切圖衍生；無外部付費服務，無實機測試。