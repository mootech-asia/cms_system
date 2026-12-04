# Christmas Star 現行原稿

依使用者提供的兔比角色設定與本次選定的聖誕活動／角色設定製作。圖像由 image_gen 產出；本資料夾保留現行製作原稿與原生姿勢，沒有新增外部圖庫素材。

- `character-setting.png`／`event-setting.png`：選定的風格與活動設定。
- `tree-turnaround.png`：核心道具正／側／背／俯視與材質對照；是造型參考，沒有交付或冒充 GLB／骨架模型。
- `stage.png`、`props.png`、`ui.png`、`titles.png`、`mall-products.png`、`share-hero.png`：分層場景、道具與介面／三語標題／商城／社群原稿。
- `base-frame.png`：七段動作共用的 400×500 RGBA 基準幀。
- `idle-1/2/3.png`、`anticipation.png`、`win-1/2/3.png`：每段 24 個連續原生姿勢圖稿；`*-frames/000.png` 至 `023.png` 是註冊腳底錨點後的權威交付序列。
- 七個同名 `.webp` 是無損動態母帶，24 幀、83／83／84ms×8、精確 2000ms。網頁改用獨立姿勢圖集，在循環邊界切換，以便固定12fps及離屏暫停；GIF只作對話預覽。
- `*-atlas-lossless.webp` 保留網頁壓縮前的圖集；目前 runtime 圖集品質94，alpha不變，實測不透明區RGB PSNR至少36dB。參數與容量見 `docs/COMPRESSION.json`。

`export.py` 從原稿輸出比例不變的靜態圖、原生姿勢與無損圖集／母帶，不使用光流、姿勢淡化或重複幀湊數。執行後可依 `COMPRESSION.json` 對無損圖集輸出品質94網頁版；需重驗尺寸、alpha、PSNR及實際畫面，再更新 manifest，不能直接覆蓋後宣稱通過。

背景音樂與聲音由本活動 `assets/js/sound.js` 的聖誕鈴聲設定即時合成，沒有假音檔或空模型。原稿不進入 Pages 首屏／部署包。
