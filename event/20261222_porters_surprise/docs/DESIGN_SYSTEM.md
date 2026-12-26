# 狗狗波特的驚喜｜Porter's Surprise｜設計系統 DS-01

> V1.0｜2026-12-25｜現行基準盤點（非改版、非使用者新美術驗收）
> CMS 基準提交 [`a76c5fac`](https://github.com/mootech-asia/cms_system/commit/a76c5fac22fbe320e93147f8d518b58a0df3e4e7)。現行真 3D 庭園活動／試玩，CMS 九入口，遊戲中心另有日補充，無真實扣款／發獎。不是原盲盒試作。
> 已鎖定規格、最新使用者決議、實際 CSS／config 的運作狀態，以各自來源為準。有差異先列待確認，不擅改；本文件不覆蓋既有設計需求和素材清單。

## 1. 視覺身份與一致性

可愛擬真黑白邊境牧羊犬波特、暖日庭園、金星虹彩泡泡是主要輪廓，獎品簿以奶油紙頁、金邊與紅橘按鈕呼應。保留原模型黑白毛、雙耳、尾巴與活潑表演；庭園保持走動、光圈地面與箭頭的真實深度，不能在平面貼畫遮擋角色。

## 2. 色彩、字體與尺寸 token

`index.html` 內嵌實際 CSS（非 config token）：`body` radial gradient `#26335e→#030615`、text `#fff`；`#hint` `#fffbe7`、`#bar #e8f2ff`、`#tickets #ffdf83`；`#book` 文字 `#222e4b`、紙 `#fffefa→#fff9ee`、底邊影 `#e1d6c7`；`#one` 使用內嵌金/紅漸層素材，不把已棄大緞帶金框恢復。共用控制 `--ev-control-ink:#fff4cd`。

獨立 `index.html` 內嵌 style 以 container `cqw/cqh`，`body font:700 16px/1.3 system-ui,Noto Sans TC,Noto Sans Thai,sans-serif`；`#stage` width100%、2:3、top `calc(47% - 69cqw)`；最終 title CSS width76%、top3.7cqh；`#hint` 4cqw gap2cqw，`#actions` 後段22cqw gap1.7cqw，`#one`48%×91%。`#book` width `min(89vw,388px)`、radius26、font500 14px/1.39；`#bar` font3.6cqw、gap1cqw。meta viewport-fit=cover，短高 <=615/440/390px、reduced-motion 分支，驗實際安全區。

數字為原始碼/規格快照，不是瀏覽器 computed style 或 WCAG 量測；後續改版驗實際 cascade。色票與字級保留原命名，不重建全活動共用色板。

## 3. 頁面流程、元件與狀態

`#loading/#percent/#retry` 金星泡泡；`#stage/#canvas/#slots` 真 3D 七泡；`#one/#all/#again/#restart`、`#stroll/#stick`、`#tickets/#history/#book/#close`、`#btnSound`、Shop、Skip、尋寶提示、`#mockPanel` 內部測試。歸零對話框 BB-30 奶油金邊＋汗滴，待機且零餘額才顯示；散步/點波特/領獎/補次隱藏。選取、單抽/全開、快照結果、走動/挖寶、零次/重開/載入失敗分清。

狀態共同契約見[活動設計系統總覽](../../DESIGN_SYSTEMS.md)；hover（可用滑鼠）、pressed、focus-visible、disabled、loading、錯誤/重試、空資料等依本活動已實作狀態驗證。未實作的共用功能先列需求，不直接添加。

## 4. 美術、動效、聲音與換圖

`config.js` 是素材檢查用，真正試玩由既有 web-preview.py 生成內嵌載入表，故不要只改 config 宣稱已接上。`docs/ASSETS.md` IMG031 英文1774×887 alpha、IMG032分享/主圖1280×832、IMG036–038繁中/韓/泰 1100×550 alpha、IMG039 loader 2112×176 12格、IMG035九格獎品756×756。garden/dog 分片和貼圖原名保留，原骨架/走跑沿用；地面箭頭 depth test，角色接地。既有 14 項音效與純音樂 B 版，BB-24 已移除人聲（包含裝置朗讀/備援），`sounds` 只引用既有；BB-29 流程以 SFX023 實際到達提示，直接試開 SFX022 屬測試。

- 素材以 [ASSETS.md](ASSETS.md)／[event manifest](../../ASSET_MANIFEST.json) 的正式 ID、原始尺寸、透明、用途、錨點、實際引用為權威；`source/` 原稿與 `assets/` 交付檔分離。不因新文件移動、重製或公開任何素材。
- 新製作如因未滿足已定案規格需要換圖，先做代表樣，在實際畫面審核，通過才批次製作；圖上不塞額外可變文字，獎名、數值與機率仍由程式。音效使用既有授權素材，確認事件同步、音量與真正靜音；不以本文件授權新增媒體。

## 5. 多語、響應式與無障礙

四語 en/ko/th/zh 隨 CMS／入口，不增加獨立語言選單；保留 BB-30 四語泡泡用完文案，英文 No bubbles left!。日文遊戲中心 logo 獨立，不視作 CMS 新語系。

- 建議 QA 門檻：正文對比≥4.5:1；一般觸控≥44px，重要主動作以56px為目標；共用圖示可見尺寸36px不任意放大。現行 CSS 若有小字、窄熱區或未驗對比，先記差距，取得新需求才改。
- 語系長文、keyboard/focus、aria-pressed/disabled/hidden、非僅色彩辨識；背景/角色動效尊重 reduced-motion，離屏不做無用繪製，實際掛起音訊。CMS iframe 安全區及手機地址列/橫屏另驗，不把模擬器當實機。

## 6. 驗收、缺口與變更界線

點擊泡泡/拖移、單/全開快照、歸零後 50 次重開與每輪已挖數歸零、資格/保底保留、十個尋寶落點、點波特→狗叫、滑動和安全區；同局切語系不重置，靜音、reduced-motion、慢網路/分片失敗；實體手機/翻譯尚待驗。勿用私人舊素材或覆原 GLB。

本次已讀來源與建立文件；**未執行遊戲、未測真機、未重做美術與程式、未實測色差/抗鋸齒/熱區/效能、無新的驗收或發布。** 後續視覺改版的基準截圖與同狀態差異、連續動效和功能測試須另交；不因本文件已存在視為 QA 通過。QA 盤點234項需使用者逐項裁示，不屬本工單。

## 7. 原始規格與實作來源

- [../docs/ASSETS.md](../docs/ASSETS.md)
- [../assets/js/config.js](../assets/js/config.js)
- [../index.html](../index.html)
- [../../README.md](../../README.md)
- [../../../HANDOFF.md](../../../HANDOFF.md)
- [專案美術與品質鐵則](../../../CLAUDE.md) · [換主題規格](../../../docs/EVENT_THEME_RESKIN.md) · [素材規格](../../../docs/ASSET_STANDARD.md) · [最新根交接](../../../HANDOFF.md)
- 技能庫：已查 [event-workflow](https://github.com/littlebow11549/skill-library/blob/2d29dd217622dbe9498f24c2c34e7d8aa095e77f/skills/event-workflow/SKILL.md)、[game-ui-art](https://github.com/littlebow11549/skill-library/blob/2d29dd217622dbe9498f24c2c34e7d8aa095e77f/skills/ui-craft/references/game-ui-art.md)、[mobile-viewport](https://github.com/littlebow11549/skill-library/blob/2d29dd217622dbe9498f24c2c34e7d8aa095e77f/skills/ui-craft/references/mobile-viewport.md)；本輪用於盤點與未來驗收規格，不做新設計/新色票。

### 貼到新對話

> 接手 狗狗波特的驚喜｜Porter's Surprise，先更新 CMS 最新分支，讀 AGENTS.md、CLAUDE.md、HANDOFF.md、event/DESIGN_SYSTEMS.md、此文件及其來源（若新版本有變先核對差異）。依共用技能庫選技能。保留已定案造型與資料/玩法邊界；先按任務做實際代表狀態的前後對比，分開記錄功能模擬、真機視覺驗收、使用者認可與發布。不自行扣點、不把候選改正式版。
## 8. AR-087 GUI 升級 V1 候選元件（2026-12-26）
熊隊長認可四頁方向，49 張獨立 2x 真透明 PNG、5 母圖。來源 assets/source/gui_v2/components/ar087-v1/。尺寸、九切、QA 見 AR087_COMPONENTS_METRICS_v1.json。夜色深藍皮革、柔光金邊、奶油紙與低裝飾紫藤，內文 #222e4b／深牌文字 #fff4cd；文字與數字由程式排。模型與朝向/材質/嘴部、庭園、七泡、Logo、藍單開與橘全開、原 Walk、BB-30 零次框、已認可聲音與 glint 不改。
- #book 收藏簿使用 book_cover/page、book_heading_plaque、book_empty_wreath 疊原 IMG035 idx2 黃禮物；不新增封面入口、保留原 rules/history/20筆、details展開捲動、現有日期與空態。角飾不遮文字，長語系多留30%。
- #rules/#tickets/#history 同一 navy tag 與原 glyph、tickets 是資訊。既有按鈕三態 alpha 同形，觸控≥44px。可選獨立 glyph 或含glyph的 footer_*，不要重疊兩次。button_primary_aux/secondary_aux 僅既有輔助鍵，不替換 Open1 / All7，generic_panel 不替換 BB-30。
- walk_instruction_sign、walk_return_plaque/ walk_paw_icon 是既有提示的裝飾；treasure_direction_arrow 僅已有真實目標時選用 HUD，原3D 深度箭頭/金爪/挖寶光、十個位置與每輪三次/50抽保底都保留。
- reward_reveal_ordinary/grand 獨立深藍金邊獎牌，左圓章固定放原獎品圖、右側程式排獎名；大獎限真正揭曉後且實際已有星券語意，不創建排序或提示未抽中的獎，不改快照/Skip/紀錄。
- 真正的 runtime 是 web-preview.py 生成 index.html 的內嵌載入表及現行 3D 場景；不只更新 config，避免覆蓋其他活動或舊 2D fallback。測試用原資料模型的安全測試狀態：Chrome 320/390/桌機/短屏/EN/KO/TH/ZH-Hant，7泡、走路/挖寶、回程、空/20筆記錄、單/全開/Skip、零次、靜音及時間；不得消耗真實資源。使用者驗收後正式更新。
