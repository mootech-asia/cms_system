# Christmas Star 交付與驗收追蹤

視覺方向已選定。提交與使用者美術終審分開；審核欄保持待審，不以功能PASS代替美術認可。

## 正式素材

| 提交 | # | 檔名 | 尺寸 | 交付路徑 | commit | 審核 | 優先 |
|---|---|---|---|---|---|---|---|
| ☐ | IMG040 | 樹上禮物獎項外觀 | 192×192 | `assets/images/icons/christmas_star_IMG040_gift.webp` | | ☐ | P0 |
| ☐ | IMG035 | 商城單抽主題宣傳圖 | 768×512 | `assets/images/mall/christmas_star_IMG035_mall-single.webp` | | ☐ | P1 |
| ☐ | IMG036 | 商城多抽主題宣傳圖 | 768×512 | `assets/images/mall/christmas_star_IMG036_mall-ten.webp` | | ☐ | P1 |
| ☐ | IMG037 | 商城超值主題宣傳圖 | 768×512 | `assets/images/mall/christmas_star_IMG037_mall-value.webp` | | ☐ | P1 |
| ☐ | IMG038 | 商城 VIP 主題宣傳圖 | 768×512 | `assets/images/mall/christmas_star_IMG038_mall-vip.webp` | | ☐ | P1 |
| ☐ | IMG019 | 全動作共用角色基準幀 | 400×500 | `assets/images/mascot/christmas_star_IMG019_poster.webp` | | ☐ | P3 |
| ☐ | IMG045 | 待機一：呼吸微笑與眨眼，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG045_idle-1-atlas.webp` | | ☐ | P3 |
| ☐ | IMG046 | 待機二：揮手，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG046_idle-2-atlas.webp` | | ☐ | P3 |
| ☐ | IMG047 | 待機三：歪頭，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG047_idle-3-atlas.webp` | | ☐ | P3 |
| ☐ | IMG048 | 開獎期待，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG048_anticipation-atlas.webp` | | ☐ | P3 |
| ☐ | IMG049 | 中獎一：拍手，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG049_win-1-atlas.webp` | | ☐ | P3 |
| ☐ | IMG050 | 中獎二：比心眨眼，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG050_win-2-atlas.webp` | | ☐ | P3 |
| ☐ | IMG051 | 中獎三：歡呼，24 原生姿勢圖集 | 1200×1000 | `assets/images/mascot/christmas_star_IMG051_win-3-atlas.webp` | | ☐ | P3 |
| ☐ | IMG026 | 獨立聖誕音樂廳舞台背景 | 750×1000 | `assets/images/scene/christmas_star_IMG026_stage-bg.webp` | | ☐ | P0 |
| ☐ | IMG039 | 三層聖誕樹，禮物與 LED 由程式獨立配置 | 680×800 | `assets/images/scene/christmas_star_IMG039_tree.webp` | | ☐ | P0 |
| ☐ | IMG025 | 聖誕活動社群分享圖 | 1200×630 | `assets/images/share/christmas_star_IMG025_share-preview.jpg` | | ☐ | P1 |
| ☐ | IMG029 | 英文立體主標 | 690×240 | `assets/images/title/christmas_star_IMG029_title-en.webp` | | ☐ | P0 |
| ☐ | IMG030 | 韓文立體主標 | 690×240 | `assets/images/title/christmas_star_IMG030_title-ko.webp` | | ☐ | P0 |
| ☐ | IMG031 | 泰文立體主標 | 690×240 | `assets/images/title/christmas_star_IMG031_title-th.webp` | | ☐ | P0 |
| ☐ | IMG002 | 紅絲絨金邊共用主按鈕 | 400×110 | `assets/images/ui/christmas_star_IMG002_btn-primary.webp` | | ☐ | P1 |
| ☐ | IMG016 | 聖誕禮物載入圖 | 480×480 | `assets/images/ui/christmas_star_IMG016_loading-emblem.webp` | | ☐ | P1 |
| ☐ | IMG022 | 角色左側獎項卡底圖 | 600×760 | `assets/images/ui/christmas_star_IMG022_modal-bg.webp` | | ☐ | P1 |
| ☐ | IMG023 | 活動日期緞帶 | 480×64 | `assets/images/ui/christmas_star_IMG023_period-badge.webp` | | ☐ | P1 |
| ☐ | IMG028 | 中獎跑馬燈框 | 690×64 | `assets/images/ui/christmas_star_IMG028_ticker-bar.webp` | | ☐ | P1 |

## 功能／動態驗證

- 25項功能／版型驗證PASS：三語×320／360／390／1440、單抽／三連／十連Skip、保存、未中返次、長名稱、空資料、零次、儲存拒絕、素材失敗重試、12fps與七段切換、減少動態與離屏暫停、與原轉盤共用座標對照。
- 33項CMS／商城／獎項配置PASS：八入口×390／1440、Shop與馬上抽、四張商品圖、3–12獎項分三層、點禮物讀完整名稱。
- 原版兩款輪盤Auto／Skip與結果圖載入回歸PASS；四款既有活動與八個CMS商城導向回歸PASS。
- 7×24 RGBA PNG，每段23個不同原生姿勢＋相同首尾，與共同base像素一致；無損WebP母帶2000ms，固定12fps播放器與離屏暫停。
- 圖集壓縮alpha不變、PSNR≥36；慢網路／CPU與聲音證據另見PERFORMANCE／AUDIO_VALIDATION。
- 原稿／多視圖／PNG序列與母帶由manifest source包列管；不部署source原稿。

## 範圍與待審

- 獎項、10次、權重與紀錄仍為既有mock資料模式；未新增正式資格／扣次／發獎／金流後端，未恢復已取消的購買與抽數連動。
- 實體手機與使用者最終美術審核未完成；瀏覽器模擬不能冒認實機。
- 發布結論以部署run與Git紀錄為準，尚未確認部署前不宣稱正式站可見。
