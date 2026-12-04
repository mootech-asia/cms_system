# 20261204_christmas_star 素材製作與用途清單

> 本表由 `python3 scripts/event-assets.py catalog` 產生；資料來源為 `event/ASSET_MANIFEST.json`。編號固定，新增素材接續編號，不重排既有編號。

檔名規則：`活動名稱_類別編號_用途描述.副檔名`。表內尺寸是目前實際交付尺寸；未標示可變更前請維持比例、透明區與錨點。按鈕、日期、次數、獎品文字保留程式疊字，活動主標分 en／ko／th 製作。

## 正式交付素材

### 圖片 — `assets/images/`

| 編號 | 檔案 | 用途 | 尺寸／時間 | 透明／格式 | 引用槽位 |
|---|---|---|---|---|---|
| IMG040 | [christmas_star_IMG040_gift.webp](../assets/images/icons/christmas_star_IMG040_gift.webp) | 樹上禮物獎項外觀 | 192×192 | 保留 alpha · webp | `images.gift` |
| IMG035 | [christmas_star_IMG035_mall-single.webp](../assets/images/mall/christmas_star_IMG035_mall-single.webp) | 商城單抽主題宣傳圖 | 768×512 | 不透明 · webp | `mallProducts.single` |
| IMG036 | [christmas_star_IMG036_mall-ten.webp](../assets/images/mall/christmas_star_IMG036_mall-ten.webp) | 商城多抽主題宣傳圖 | 768×512 | 不透明 · webp | `mallProducts.ten` |
| IMG037 | [christmas_star_IMG037_mall-value.webp](../assets/images/mall/christmas_star_IMG037_mall-value.webp) | 商城超值主題宣傳圖 | 768×512 | 不透明 · webp | `mallProducts.value` |
| IMG038 | [christmas_star_IMG038_mall-vip.webp](../assets/images/mall/christmas_star_IMG038_mall-vip.webp) | 商城 VIP 主題宣傳圖 | 768×512 | 不透明 · webp | `mallProducts.vip` |
| IMG019 | [christmas_star_IMG019_poster.webp](../assets/images/mascot/christmas_star_IMG019_poster.webp) | 全動作共用角色基準幀 | 600×750 | 保留 alpha · webp | `mascot.poster` |
| IMG045 | [christmas_star_IMG045_idle-1-atlas.webp](../assets/images/mascot/christmas_star_IMG045_idle-1-atlas.webp) | 待機一：呼吸微笑與眨眼，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.idle.0` |
| IMG046 | [christmas_star_IMG046_idle-2-atlas.webp](../assets/images/mascot/christmas_star_IMG046_idle-2-atlas.webp) | 待機二：揮手，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.idle.1` |
| IMG047 | [christmas_star_IMG047_idle-3-atlas.webp](../assets/images/mascot/christmas_star_IMG047_idle-3-atlas.webp) | 待機三：歪頭，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.idle.2`、`mascot.lose` |
| IMG048 | [christmas_star_IMG048_anticipation-atlas.webp](../assets/images/mascot/christmas_star_IMG048_anticipation-atlas.webp) | 開獎期待，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.spinning` |
| IMG049 | [christmas_star_IMG049_win-1-atlas.webp](../assets/images/mascot/christmas_star_IMG049_win-1-atlas.webp) | 中獎一：拍手，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.result.0` |
| IMG050 | [christmas_star_IMG050_win-2-atlas.webp](../assets/images/mascot/christmas_star_IMG050_win-2-atlas.webp) | 中獎二：比心眨眼，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.result.1` |
| IMG051 | [christmas_star_IMG051_win-3-atlas.webp](../assets/images/mascot/christmas_star_IMG051_win-3-atlas.webp) | 中獎三：歡呼，6關鍵姿勢經DIS補間的24幀高清圖集 | 3600×3000 | 保留 alpha · webp | `mascot.result.2` |
| IMG026 | [christmas_star_IMG026_stage-bg.webp](../assets/images/scene/christmas_star_IMG026_stage-bg.webp) | 獨立聖誕音樂廳舞台背景 | 750×1000 | 不透明 · webp | `images.stageBg` |
| IMG039 | [christmas_star_IMG039_tree.webp](../assets/images/scene/christmas_star_IMG039_tree.webp) | 三層聖誕樹，禮物與 LED 由程式獨立配置 | 680×800 | 保留 alpha · webp | `images.tree` |
| IMG025 | [christmas_star_IMG025_share-preview.jpg](../assets/images/share/christmas_star_IMG025_share-preview.jpg) | 聖誕活動社群分享圖 | 1200×630 | 不透明 · jpg | 共用 CSS／社群 metadata 引用 |
| IMG029 | [christmas_star_IMG029_title-en.webp](../assets/images/title/christmas_star_IMG029_title-en.webp) | 英文立體主標 | 690×240 | 保留 alpha · webp | `images.title.en` |
| IMG030 | [christmas_star_IMG030_title-ko.webp](../assets/images/title/christmas_star_IMG030_title-ko.webp) | 韓文立體主標 | 690×240 | 保留 alpha · webp | `images.title.ko` |
| IMG031 | [christmas_star_IMG031_title-th.webp](../assets/images/title/christmas_star_IMG031_title-th.webp) | 泰文立體主標 | 690×240 | 保留 alpha · webp | `images.title.th` |
| IMG002 | [christmas_star_IMG002_btn-primary.webp](../assets/images/ui/christmas_star_IMG002_btn-primary.webp) | 紅絲絨金邊共用主按鈕 | 400×110 | 保留 alpha · webp | `images.btnGo`、`images.btnPrimary` |
| IMG016 | [christmas_star_IMG016_loading-emblem.webp](../assets/images/ui/christmas_star_IMG016_loading-emblem.webp) | 聖誕禮物載入圖 | 480×480 | 保留 alpha · webp | `images.loadingEmblem` |
| IMG022 | [christmas_star_IMG022_modal-bg.webp](../assets/images/ui/christmas_star_IMG022_modal-bg.webp) | 由頂端長繩懸掛的木質結果吊牌 | 600×760 | 保留 alpha · webp | `images.modalBg` |
| IMG023 | [christmas_star_IMG023_period-badge.webp](../assets/images/ui/christmas_star_IMG023_period-badge.webp) | 活動日期緞帶 | 480×64 | 保留 alpha · webp | `images.periodBadge` |
| IMG028 | [christmas_star_IMG028_ticker-bar.webp](../assets/images/ui/christmas_star_IMG028_ticker-bar.webp) | 中獎跑馬燈框 | 690×64 | 保留 alpha · webp | `images.tickerBar` |
| IMG052 | [christmas_star_IMG052_rope.webp](../assets/images/ui/christmas_star_IMG052_rope.webp) | 一體式完整長繩，單次貼圖、不重複拼接，末端接入木牌繩結 | 64×1536 | 保留 alpha · webp | `images.rewardRope` |

### 背景音樂 — `assets/music/`

| 編號 | 檔案 | 用途 | 尺寸／時間 | 透明／格式 | 引用槽位 |
|---|---|---|---|---|---|

目前採程式合成／未配置背景曲；不建立假的音檔。

### 音效 — `assets/sounds/`

| 編號 | 檔案 | 用途 | 尺寸／時間 | 透明／格式 | 引用槽位 |
|---|---|---|---|---|---|

目前採程式合成／未配置背景曲；不建立假的音檔。

### 視覺特效 — `assets/effects/`

| 編號 | 檔案 | 用途 | 尺寸／時間 | 透明／格式 | 引用槽位 |
|---|---|---|---|---|---|

此活動目前未使用此類素材；新主題有需要時新增正式槽位。

### 3D 物件與貼圖 — `assets/3d/`

| 編號 | 檔案 | 用途 | 尺寸／時間 | 透明／格式 | 引用槽位 |
|---|---|---|---|---|---|

此活動目前未使用此類素材；新主題有需要時新增正式槽位。

## 程式生成的動態／3D 物件

以下不是遺漏的模型或影片檔；圖檔控制視覺材質，程式控制幾何與動態。換造型、UV 或骨架時需工程配合。

| 編號 | 程式來源 | 用途 |
|---|---|---|
| CODE001 | [assets/js/tree.js](../assets/js/tree.js) | 三層樹禮物動態配置、減速追光、批次抽獎與不遮角色的結果卡 |
| CODE002 | [assets/js/actor.js](../assets/js/actor.js) | 12fps高清姿勢圖集播放器、循環邊界切換、有限圖集快取與離屏暫停 |
| CODE003 | [assets/css/theme.css](../assets/css/theme.css) | 獨立 LED 光帶、待機與開獎追光 |
| CODE004 | [assets/js/sound.js](../assets/js/sound.js) | 聖誕鈴聲背景樂、抽獎、揭曉與領取聲音合成 |
| CODE005 | [index.html](../index.html) | 補充樹底中央金屬掛鉤，配合3–12禮物與既有鉤子座標；掛環與鉤心對位 |

## 製作原稿

原稿與正式交付分離；序列幀／分層檔內部名稱保留，外層套用活動前綴與來源編號，避免破壞關鍵幀對應。字型授權與角色設定說明隨原稿保留。

| 分類 | 原稿包 | 用途 | 檔案數 |
|---|---|---|---|
| 圖片 | [source/images/christmas_star_SRC001_locked_art](../source/images/christmas_star_SRC001_locked_art) | 選定設定圖、原生角色序列、共用基準幀、無損母帶、分層場景與 UI／三語主標／商城原稿及匯出程式 | 11 |
| 圖片 | [source/images/christmas_star_SRC002_motion_flow](../source/images/christmas_star_SRC002_motion_flow) | 1536px高清角色與512px六關鍵姿勢、600×750全身DIS序列／母帶／圖集、木牌長繩原稿及可重建配方 | 195 |

## 製作／替換驗收

1. 依本表逐項製作，三語主標不可漏交；同槽位換圖保持檔名、尺寸、透明與定位。
2. 可編輯原稿放 `source/<分類>/`；網頁檔放 `assets/<分類>/`，不可把原稿加入首屏。
3. 圖片維持透明邊緣與主題材質；動畫維持畫布、循環時間、腳底基準與安全邊界；音樂可循環、音效依事件觸發。
4. 共用按鈕與借用的獎項圖示／音效見下表，不複製成另一份。新主題可改 config 槽位為自己的素材。
5. 執行 `python3 scripts/event-assets.py check`、交付檢查及實際手機／桌機流程驗證；更新 JS／CSS 版本碼後發布。

## 跨活動／共用引用

| 槽位 | 所屬素材 |
|---|---|
| `images.infoBg` | `../20261111_lucky_wheel/assets/images/scene/lucky_wheel_IMG015_info-bg.webp` |
| `images.soundOn` | `../shared/assets/images/shared_IMG004_icon-sound-on.webp` |
| `images.soundOff` | `../shared/assets/images/shared_IMG003_icon-sound-off.webp` |
| `images.share` | `../shared/assets/images/shared_IMG002_icon-share.webp` |
| `images.chancesBadge` | `../20261111_lucky_wheel/assets/images/ui/lucky_wheel_IMG005_chances-badge.webp` |
| `images.cardFrame` | `../20261111_lucky_wheel/assets/images/ui/lucky_wheel_IMG003_card-frame.webp` |
| `images.cardTitle` | `../20261111_lucky_wheel/assets/images/ui/lucky_wheel_IMG004_card-title.webp` |
| `images.footerDeco` | `../20261111_lucky_wheel/assets/images/scene/lucky_wheel_IMG006_footer-deco.webp` |
| `images.rotateHint` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG012_icon-rotate.webp` |
| `sounds.hover` | `../20261111_survival_spin/assets/sounds/survival_spin_SFX002_hover.mp3` |
| `sounds.click` | `../20261111_survival_spin/assets/sounds/survival_spin_SFX001_click.mp3` |
| `sounds.rewardLose` | `../20261111_survival_spin/assets/sounds/survival_spin_SFX003_reward-lose.mp3` |
| `assetSpecs.share` | `../shared/assets/images/shared_IMG002_icon-share.webp` |
| `defaultContent.prizes.0.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG008_icon-cash.svg` |
| `defaultContent.prizes.1.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG013_icon-spin.svg` |
| `defaultContent.prizes.2.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG007_icon-bonus.svg` |
| `defaultContent.prizes.3.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG011_icon-points.svg` |
| `defaultContent.prizes.4.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG009_icon-coin.svg` |
| `defaultContent.prizes.5.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG010_icon-gift.svg` |
| `defaultContent.prizes.6.icon` | `../20261111_lucky_wheel/assets/images/icons/lucky_wheel_IMG014_icon-thanks.svg` |
