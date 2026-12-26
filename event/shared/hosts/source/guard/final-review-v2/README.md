# AR-100 守衛：10 動作與近遠景候選 V2

熊隊長通過 idle / joy_big 代表樣後追加其餘八段。本次僅角色服裝、頭罩、面罩與動作，不含任何武器或裝備模型，不進正式分支，不改程式，不新增 Tripo 點數。

- 原始綁骨：`../rig-review-v1/`，commit 08dc236c3fe26a7762e26208eb965bd37351022d，不覆蓋。
- `AR100_Guard_All10_Source_V2.glb`：保留原始 65 joints、52 weighted joints、全部十段 24fps 原創 keyframe。原核可的 idle 及 joy_big 動作 accessor 內容未修改。`author-all10.cjs`/`motion-review.json` 為原創骨架動作實作及量測。
- `guard-near-v2.glb`：1,142,392 bytes、22,786 tris、13,601 verts、31 weighted joints。Albedo 2048、normal/RM 1024、白圓透明貼圖 2048。
- `guard-far-v2.glb`：497,620 bytes、5,103 tris、3,821 verts、31 weighted joints。Albedo 1024、normal/RM 512、白圓透明貼圖 1024；保留相同十段時間與端點，key 簡化上限 0.55 度及 0.28mm。兩版需支援 EXT_meshopt_compression / MeshoptDecoder；Meshoptimizer 0.22.0 MIT，官方 npm 套件供應鏈記錄見 meshoptimizer/。
- 高 1.49999987m、+Z 正面、靜態腳底 Y 0.00000013m，四指骨每手、每頂點最多四個非零 influence，無無效權重；頭罩 1072 頂點另用子骨跟隨頭部。三個 mesh node 分別 body/hood/mask，五個材質 Fabric、HoodFabric、Leather_Gloves_Belt_Boots、FaceMask、WhiteCircle_Independent。白圓 8,139 個原始白色 UV pixels 擷取並在原面罩補色，獨立 alpha 疊圖及 emissiveFactor，0/1 近遠截圖附上。
- 動作：idle 4s、idle_look 3s、anticipate 2s、point 1.2s、joy_small 1.5s、joy_big 3s、sad 2s、wave 2s、salute 1.6s、dance 4s。全部回到 idle 起始姿態，point 在 0.5s 指出；原始肌膚權重逐幀測量、足部 IK。
- 實際模型 QA：Chrome 以原始壓縮資料、官方 Meshopt 解碼器及實際 CPU skin vertex matrix 檢查每版 594 個樣本，共 1188，皆 0 非有限頂點。近景喜悅最高離地 28.06cm、最低地面誤差 0.00138mm；遠景 28.06cm、最低地面誤差 2.216mm。官方解碼驗證 283/439 buffer views、0 mismatch（循環置換 triangle 視作等價）。請見近遠景 contact boards、glow boards 及 JSON 數據。`motion-review.json` 內尚待優化的說明只指未優化的 raw-source 文件，近遠版量測看 `optimized-qa.json`。
- 已知限制：手指合併、頭罩跟隨使近遠版相對原始骨架略異；未新增裝備；未做正式遊戲接入、實機手機效能、遊戲燈光和動作切換驗收。此為獨立 art branch 候選，不能當作完整成品或正式上線。