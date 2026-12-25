# AR-066 聖誕女孩 · 骨架代表樣（待驗收）

2026-12-25；依 Games AR-066 §2–5、AR-074 動作總單 §2、§3（先交 2 段，不改現有活動）。中央指派④美術／⑥角色動作；工作分支 CMS `art/ar066-rabbit-christmas`，建議歸於 `event/shared/hosts/source/christmas/rig-sample-v1/`。此地是候選工作原稿，不是正式 runtime。原高模另存於同角色 `body-h35-4k`，不覆蓋。

## 設計調用紀錄

技能庫 main `aa4c7d87d360a26862b64ca69dba1808d4b87e7f`，已查 README、projects/cms_system.md、character-rig、character-clips、character-review、character-factory、game-feel、event-workflow、character-motion-rabbit、NOTES N03/N06，以及 CMS AGENTS/CLAUDE/HANDOFF/ASSET_STANDARD。
- 原高模與四面參考已驗收。採以測量的正側面 landmark、切片與射線定位關節；原高模材質保留，先減面再綁骨，手臂/裙襬/頭髮/斗篷獨立變形區域；不是重新生成角色。
- 共同 idle 姿態作為兩段首尾；joy_big 採蓄力、3 格加速、凌空、落地壓縮、收勢，頭髮／斗篷延後 2 格。腳踝解析 IK 及每格最低網格地面校正；量測位移並在前/側/手機尺寸實際 Three.js 播放。
- 不使用既有兔比 2D DIS 光流：本單明確是真 3D 骨架＋幾何形變；不得把兩種流程混稱。沒有新付費服務。
- 局部眼口網格細分保留 UV；不用遮嘴貼片或假表情替換。鼻、頭髮、星髮夾、酒紅絨裙、白毛邊、金星繡紋、金扣短靴保留原造型。

## 原稿與候選

- 高模 SHA256 `ddef545503c02459d51211778943fa5abd741c48477adac3ea035edfd3e06032`，4,924,594 三角面；先前 360° 代理 295,464 三角面作為本次減面輸入，由原始高模實際減面，而非重新生成。保留三張原始 4K 貼圖在 `textures4k/`；原 4K GLB 高模也在原歸檔。
- `Christmas_Jiyoon_Rig_Sample.blend`：可編輯 Blender 原稿（骨架、皮膚權重、五組表情、兩段 24fps）。
- `Christmas_Jiyoon_Rig_Sample.glb`：未壓縮 4K 版，glTF +Z 正面、Y-up、腳底最低 z(Blender)/y(glTF) = 0；身高 1.500m（T字原模）。
- `Christmas_Jiyoon_Rig_Candidate.glb`：試閱 Meshopt 壓縮版，1,693,268 bytes，2048 basecolor／1024 normal+RM。這不是正式 runtime；遠版 ≤6k/500KB 與其他 8 段先停等代表樣認可。
- 22,936 三角面；33 個骨架節點（其中 32 根變形骨）；每頂點 ≤4 影響，歸一化最大誤差 1.2923e-7；頭髮6、裙襬4、斗篷2、jaw1。獨立金飾材質選取 758 面，UV 繼承原貼圖。原高模是融合殼，尚未做可拆頭髮／服裝拓撲；骨架已讓它們分區跟隨，不能等同獨立換裝件。
- 表情鍵 `blink, smile, mouthOpen, surprise, sad`。原生微張嘴有凹進口腔；閉口基底＋下唇頂點張合、下巴骨同步，非遮罩貼片；大開心嘴部在兩段動作中值從 0.06→1.0。沒有另建完整牙齒／舌頭口腔拓撲。

## 動作／證據

| 動作 | 時長/格率 | 共同首尾 | 量測 |
|---|---|---|---|
| idle | 4.000s/24fps | 97 個含端點骨架鍵；96 播放影格 | 左右移重心 2.4cm，地面 IK、呼吸、眨眼 |
| joy_big | 3.000s/24fps | 73 個含端點骨架鍵；72 播放影格 | 0.5 秒蹲 14.5cm、3 格發力、1 秒峰值根骨升 31cm、髖高較待機增 33.2cm、全身最低點離地最高 36.1cm；1.5~1.625s 落地壓縮，雙手再次高舉後回待機 |

`rig_metrics.json` 每格量實際 Blender 評估網格上下界、足踝、髖、頭、雙手及胸髮旋轉。兩段首尾所列欄位數值相同。足踝地面 XY 相對起始偏移最大 2.08e-7m，地面評估最低點 -2.05e-7m；這是解析關節與網格高度，不是鞋底所有點的滑動或真機測試。身體腰胸反向扭動，joy_big 設計扭轉峰值19°（配合俯仰22°）而非只動手；未改任何 gameplay 接觸點。

實際 Three.js Meshopt/GLTFLoader webGL 預覽，390×844 以現行 CSS 主角區塊尺寸上限 261px寬×326px高估算，角色約 270px高；中立測試舞台不是活動直播頁，未部署，也未使用手機真機。手機圖 `game_idle_0.042.png`、`game_joy_big_1.042.png`。前側相同鏡頭 `Christmas_motion_contact_sheet.jpg`；實際嘴部 morph 0/1 圖 `Christmas_mouth_morph_review.jpg`。

## 待改／驗收界線

第一版肩袖有拉花，後修正頭髮、手腕權重與披肩動作。V5 補眼口局部拓撲；手腕明顯變乾淨，保留真實口腔。大開心抬手極限側面披肩仍有較長拉伸摺痕、原高模後髮有小暗點；近距離眨眼仍有角狀眼皮與睫毛摺痕，不是完整乾淨的眼瞼，需再精修。 `deformation_check.json` 取 14 個代表幀，mesh edge 相對 T字休息形，idle 最大邊伸長 66mm；joy 最大 147.5mm（非嚴格自相交檢查）。不得聲稱所有穿插都已排除。這些影響後續代表樣驗收；不以數字或效果圖冒充最終合格，先供總監及使用者按實際影片判斷，整體視覺通過後才批次。遠版、其餘角色動作與正式遊戲整合尚未做。

### 可重建方式

`christmas-lod.mjs` 先以已歸檔原模（按原 manifest 還原）為起點：`node christmas-lod.mjs Christmas_Jiyoon_Body_H35_4K.glb preview.glb .06 .006` 得到 360° 代理，接著 `node christmas-lod.mjs preview.glb christmas_base.glb .075 .018`。本次實際使用已驗收的代理，並在 `christmas_base.glb` 上做局部網格精修，Blender 4.3.2 `blender -b -t 2 -P build.py`；GLB 匯出候選 `node pack_runtime.mjs Christmas_Jiyoon_Rig_Sample.glb Christmas_Jiyoon_Rig_Candidate.glb near`。既有已完成的 .blend 可直接獨立開啟，不需要原始 GLB。配套依賴版本見 package-lock.json。

實際原速影片 `Christmas_idle_front_side.mp4`（96 影格，4.000s）及 `Christmas_joy_big_front_side.mp4`（72 影格，3.000s），前／側各在同一畫面的兩個視窗、480×400、24 fps；每格皆是 Three.js 評估與渲染，JPEG 擷取 SHA256 全部不同，非插幀或重複畫格。合輯 `Christmas_motion_review.mp4` 168 影格／7.000s。個別影片與實測摘要見 `video_review.json`，各檔雜湊在 `manifest_sha256.json`。
