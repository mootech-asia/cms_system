# Event 活動與素材總覽

六款活動使用相同素材分類與命名規格。正式交付、可編輯原稿和共用資源分開存放；不保留淘汰版本、快取及舊測試輸出，歷史版本由 Git 回溯。

| 活動 | 入口 | 素材編號／用途／規格 |
|---|---|---|
| Lucky Wheel 幸運轉盤 | [20261111_lucky_wheel](20261111_lucky_wheel/index.html) | [素材清單](20261111_lucky_wheel/docs/ASSETS.md) |
| Survival Spin 生存輪盤 | [20261111_survival_spin](20261111_survival_spin/index.html) | [素材清單](20261111_survival_spin/docs/ASSETS.md) |
| Cosmic Magic Card Pack 宇宙卡包 | [20261118_card_pack](20261118_card_pack/index.html) | [素材清單](20261118_card_pack/docs/ASSETS.md) |
| Desert Treasure Blind Box 沙漠寶箱 | [20261118_blind_box](20261118_blind_box/index.html) | [素材清單](20261118_blind_box/docs/ASSETS.md) |
| Sweet Kingdom Drop 彩虹慶典 | [20261202_sweet_kingdom](20261202_sweet_kingdom/index.html) | [素材清單](20261202_sweet_kingdom/docs/ASSETS.md) |
| Christmas Star 聖誕星願 | [20261204_christmas_star](20261204_christmas_star/index.html) | [製作規格](20261204_christmas_star/docs/DESIGN_TASKS.md)／[規格鎖定](20261204_christmas_star/docs/SPEC_LOCK.json) |
| Shared 共用素材 | 按鈕、耗盡狀態徽章、批次計數提示音 | [共用清單](shared/docs/ASSETS.md) |

正式站的獎項、次數與紀錄仍使用 mock 資料，尚未串接正式後台。美術交付和人工審核狀態另見各活動 docs/DELIVERY_CHECKLIST.md；歷史淘汰列不再當成現行交付需求。

## 兔比素面背心影響範圍

排查基準為 `cms_system` 的 `main@2cf3aaa`。逐一對照六個活動入口、設定檔、執行時圖片／3D 貼圖、分享圖、原稿與共用引擎。兔比露出的背心須保留布紋、原配色、拉鍊與縫線，移除公司圖形及 MOOTECH 字樣。

| 活動 | 檢查結果 | 修改與證據 |
|---|---|---|
| 幸運轉盤 Lucky Wheel | 玩家會看見改動。載入海報及待機、轉動、揭曉、未中獎四種狀態均使用有胸繡的兔比。 | 替換 [IMG017–021 播放素材](20261111_lucky_wheel/assets/images/mascot/)。[播放設定](20261111_lucky_wheel/assets/js/config.js)沿用原路徑。已同步 SRC003 動畫複本、[SRC004 姿勢與序列](20261111_lucky_wheel/source/images/lucky_wheel_SRC004_rabbit-fullpose-v4/)、SRC005 角色設定板與 SRC007 舊分享原稿。現行 IMG025 分享圖只有輪盤。 |
| 宇宙卡包 Cosmic Magic Card Pack | 宇宙幻術師是同一隻兔比。[兩份 SRC001 設定圖](20261118_card_pack/source/images/card_pack_SRC001_character/)的角色視角、表情胸緣及身高對照需補布。 | 更新兩份設定圖與製作指引。檢視[卡包 3D 貼圖](20261118_card_pack/assets/3d/textures/)，3D004、005、008 的角色胸前已是素面，3D006 使用抽象星圖。3D004 一般包與 3D008 隱藏包封口下方的公司標與光暈已去除；四款商城商品圖及分享預覽已核對。 |
| 生存輪盤 Survival Spin | 紅衣蒙面守衛。幸運轉盤舊入口 `survival.html` 及 `?skin=survival` 會轉到此活動。 | [角色設定與資源](20261111_survival_spin/assets/js/config.js)、分享圖、舊皮膚與動作原稿均已核對。 |
| 沙漠寶箱 Desert Treasure Blind Box | 主持角色是精靈；箱體、燈與其貼圖屬道具。 | [活動設定](20261118_blind_box/assets/js/config.js)指定 IMG003 精靈海報。共用拆盒引擎依各活動設定取圖。 |
| 彩虹慶典 Sweet Kingdom Drop | 畫面使用糖果角色；與卡包共用引擎，載入自己的包材與場景。 | 依[活動設定](20261202_sweet_kingdom/assets/js/config.js)對照素材與分享圖。 |
| 聖誕星願 Christmas Star | 主持人是穿紅裙的聖誕女孩。原稿、預覽與工具中的 `rabbit` 指借用兔比全姿勢補間工法。 | 核對[主持人播放程式](20261204_christmas_star/assets/js/actor.js)、海報、動畫圖集與[原稿工法](20261204_christmas_star/source/images/christmas_star_SRC011_rabbit-anticipation/)。 |

**共用層與後續製作。** [shared](shared/) 與 [_template](_template/) 已核對。共用拆盒引擎的模型使用各活動傳入的貼圖，共用按鈕、音效、模板均未發現兔比衣物。已同步[品牌設定圖](../brand/moo-rabbit/01_character/turnaround-sheet.png)、29 張靜態母稿與交付圖、品牌通話動畫、[A9 校樣和提案](../docs/art-requests/v7-a9-tubi-mascot-icons.md)及生成／驗收指引。另查[官網品牌鏡像](https://github.com/mootech-asia/mootech_website/tree/main/brand/moo-rabbit)：其正面原圖的 Git blob（`9bc7c83`）仍與本次修正前完全相同。鏡像的 `07_motion/` 只有 README，動畫指回本專案；官網目前的 `brand/` 目錄沒有另存兔比 ZIP。下游同步時應使用此版品牌圖，並由現有歸檔工具重建下載包。

**驗證。** 以 390 px 寬的 Chromium 載入六個本機入口，均回應 HTTP 200。Lucky Wheel 的基準姿勢、24 張原生姿勢與 192 個序列幀已比對；四段正式 WebP 各為 400×500、47 幀、總長 2,000 ms。獨立檢查逐幀比對 50% 透明度輪廓與循環接點，並放大檢查兩份活動設定板中的側身、表情小格與比例兔。熊北及版頭公司識別沿用原設定。這次檢查涵蓋本機素材與入口，正式部署及社群平台既有快取另計。

## 統一資料夾結構

```text
event/
├── YYYYMMDD_event_name/
│   ├── index.html
│   ├── README.md
│   ├── assets/
│   │   ├── images/     IMG：場景、三語主標、UI、角色、分享圖
│   │   ├── music/      BGM：背景音樂
│   │   ├── sounds/     SFX：操作、開啟、揭曉、領獎音效
│   │   ├── effects/    VFX：粒子、風沙、光暈、反光貼圖
│   │   ├── 3d/         3D：textures 貼圖、models 模型（有實檔才建子目錄）
│   │   ├── css/        結構與主題色票
│   │   └── js/         config 素材槽位、資料與玩法
│   ├── source/         同五類的可編輯原稿、母帶、角色序列與授權
│   └── docs/ASSETS.md  編號、用途、規格、引用與換圖驗收
├── shared/             共用引擎、元件、素材與原稿
├── _template/          新活動製作標準與建立方法
└── ASSET_MANIFEST.json 唯一素材登錄資料，清單由此產生
```

正式檔名以活動名稱開頭，例如 `card_pack_3D001_pack-back.webp`。IMG／BGM／SFX／VFX／3D 各自編號；既有號碼不重排。原稿包用 `活動名稱_SRC編號_用途`，序列幀／分層圖內部檔名維持關聯。

五類目錄的 README 是素材製作指引；未使用的類別明確標為不適用，不建立假圖、靜音檔、空模型或空子目錄。現行兩款 3D 活動的幾何由 `shared/unbox-3d/js/scene.js` 即時生成，交付的是各面貼圖，沒有 GLB／FBX 檔。

## 新建活動與換主題

完整規格見 [新活動範本](_template/README.md)。

```bash
python3 scripts/event-assets.py init --from 20261118_card_pack --name 20261201_winter_pack
python3 scripts/event-assets.py catalog
python3 scripts/event-assets.py check
node scripts/check-event-structure.cjs
```

建立工具繼承所選玩法的完整素材槽位，產生待製作清單，不複製舊主題美術。檢查工具會攔截缺檔、額外未登錄素材、無引用素材、編號／命名錯誤、尺寸或指紋不符及快取廢檔。

同玩法與相同尺寸、透明區、錨點、UV、動畫時長下，替換素材表對應圖檔即可換圖；色票在 config 引用的 CSS，文案由 config／i18n 控制。三語主標各自製作，按鈕、日期、次數與獎項文字維持 DOM 疊字。改模型輪廓、骨架或玩法仍需工程修改及驗證。

共用資源不複製到每個活動。素材清單列出跨活動的借用依賴；新主題可在 config 改用專屬素材。兩個轉盤目前各自保留玩法程式；卡包／寶箱共用 unbox-3d 引擎。共享修改需回歸兩個活動。

## 相容入口與共用介面

Lucky Wheel 的 `survival.html` 和 `skins/survival/img/share-preview.jpg` 是既有公開分享連結，保留作轉址／社群圖相容用途，屬有用資源。

四款活動共用 `shared/buttons/buttons.css`、`shared/loading/loading.css`、`shared/records/`、`shared/event-runtime.js` 與 `shared/css/desktop-scrollbars.css`。分享、音效及導覽按鈕共用一套可換色素材；回到頂部、紀錄分頁與生命週期暫停沿用既有程式。

## 商城購買入口

四款活動的 `#btnShop` 放在主要操作按鈕下方、跑馬燈上方，沿用各活動 `btnPrimary` 主題底圖，顯示購物車與完整多語購買文案。音量按鈕在獨立／內嵌頁一律靠最右，語系隱藏時也保持位置。依最新確認，位置以操作區箭頭為準，短螢幕可捲動至此，不再固定於頂端工具列。由 `shared/event-runtime.js` 統一處理導向。

- CMS 內嵌：導向目前版本的 `mall.html`，使用 `_parent` 更新 CMS 前台；若 CMS 在 studio 預覽 iframe 裡，保留 studio 外層。
- 獨立頁：若有同源 CMS 來源，沿用其版本；其餘預設 `../../v2/site/mall.html`，不另開分頁。
- 正式專屬商城：在該活動 `assets/js/config.js` 的 EVENT_CONFIG 物件加入 `shopUrl: 'https://商城網域/購買頁'` 即可覆寫；只接受 HTTP／HTTPS，相對網址以活動頁為基準，無效值回退既有商城。未指定 lang 時帶入目前公開語系，內部 zh 預覽帶 en。
- 次數用完仍可前往商城。本次只有導向入口，不恢復先前已取消的「商城購買次數與 event 次數連動」。

驗證：`CHECK_BASE=http://127.0.0.1:8900 node scripts/verify-event-shop.cjs`；涵蓋獨立頁三語與 320×568／360×640／390×844／1440×900 的操作區順序、音量靠右及無遮擋、八種 CMS 前台 390×640 內嵌的四款活動、零次數、鍵盤、專屬／無效網址及 studio 巢狀預覽。


## 四款商城主題商品圖

八個 CMS 商城入口共用 `shared/mall-products.js` 與 `shared/css/mall-products.css`，提供卡包／寶箱／Lucky Wheel／Survival Spin 四個活動選項，各有 single／ten／value／vip 四個商品圖槽。

- 正式圖各自歸於活動 `assets/images/mall/`，母稿歸 `source/images/`；唯一圖片路徑由各 `config.js` 的 `mallProducts` 提供，商城 HTML 僅保留四個 `data-mall-tier` 槽位，避免換圖需逐版改路徑。程式不預載未選活動的圖片，圖片在接近可視區時載入。
- 預設卡包；`mall.html?event=card_pack|blind_box|lucky_wheel|survival_spin` 可直接指定活動。活動的 Shop 入口會自動帶入自己的 event，明確指定外部 shopUrl 時保留原配置。
- 切換串行載入並快取活動 config；圖、標題、前往活動連結與獎項清單來源一起更新。載入中停用獎項清單，失敗保留前一個主題，顯示重試提示。選項支援 en／ko／th／zh 並跟隨商城語系。
- 圖中物件組合為宣傳示意，不代表物理張數；抽數、價格與優惠以原商城方案文字為準。購買入口目前仍是前往活動的原型連結，沒有下單或後端次數串接。
