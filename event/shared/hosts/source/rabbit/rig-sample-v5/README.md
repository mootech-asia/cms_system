# AR-066 兔比：骨架與兩段代表動作（V5 候選）

**待使用者驗收；非正式 runtime、未接入遊戲。** 使用已認可 Rabbit_Body_H35_4K.glb 原模（原始 SHA-256 a51beaedd6991ab12f05ba188f0a1272cde6f469eaa02c1ac0bc4cad5e68347a）。沒有重生成、沒有新扣 Tripo 點數。造型、材質貼圖、服裝及漸層墨鏡維持核准版。

## 製作與選用技能

- 查 Games AR-066 §3–5、AR-074 §2、§4.1、共用技能庫 character-factory / character-rig / character-clips / character-review、CMS character-motion-rabbit 與美術品質鐵則；本批為真正 3D 骨架，不冒稱舊的 2D 光流方式。主責美術／角色動作，中央收件與使用者視覺關卡。
- meshoptimizer 提取約 0.48% 基礎面數；低模焊接 UV loop 邊界，局部嘴鼻 420 個邊增面，586 個局部候選點投影至同一原模 6%（300k）審查代理；未重生面孔。保留 4K 貼圖，將過強法線強度調至 0.52。實際 24,597 三角面，六個 skinned meshes（主體、耳 L/R、墨鏡鏡片、耳機、拉鏈扣）。六材質，鏡片獨立 emissive map/strength，供引擎控制；表面分件沿貼圖/座標選取，非封閉可獨立卸除的完整配件重拓撲。
- 耳各兩根、下巴、尾、四肢與軀幹；23 根骨（22 變形、1 root），每個頂點 ≤4 influences。Blender Z 向上、面向 -Y，glTF 座標面向 +Z，腳底為 0m。以耳根／頭帶頂處原模 z=.815 作為不含耳身高基準，縮放 1.5/.815；原姿完整含耳高約 1.840m（待動作中實測外框另列）。
- 真正嘴部張合：下唇及舌的幾何 0→1，無貼片/圖像交換；290 個原閉嘴局部主要頂點，閉嘴位移最大約 0.0876m（另有兩輪局部鄰接平滑），持續在 idle 及 joy_big 內使用。另附 smile、surprise、sad morph；兔比不做 blink，獨立鏡片材質可由遊戲調亮暗（未採 KHR_animation_pointer，不假稱已接入）。
- idle 4 秒、joy_big 3 秒；每幀 24fps key，統一首尾姿勢。大開心包含蹲低、腰胸動作、快速起跳、耳尖延後、落地收縮、第二下小跳、雙手高舉及回待機。腳掌用解析二節 IK 固定接觸點；V5 修正外側手臂 top head 權重及外腳誤權重。
- 此批源用 Blender 4.3.2、未壓 4K GLB / 可編輯 BLEND。只先驗兩段，不提前做完整 10 段、遠看版本或 2MB/500KB runtime。

## 量測與證據

GLB 重新匯入 Blender，逐幀計算變形後 skinned mesh（排除 importer Icosphere 骨架 widget）：
- 97/73 幀（含端點）；兩動作首尾與 idle↔joy 首姿 bounds 差 0m。
- idle 地面最低 0.0528 mm；站地足底頂點群 XY 質心偏移最大 0.0082 mm。
- joy_big 地面最低 0.0571 mm；最低腳底頂點峰值 306.14 mm，站地質心 XY 偏移最大 0.00026 mm；量測對象是足底頂點群，而非一般骨骼 root。
- 局部邊長延伸最大 idle 38.49 mm / joy 115.72 mm，99.5 百分位上限 13.23 / 37.38 mm，落地後側腿及衣襬部分仍偏粗；不把 bounds/地板量測當全部網格無穿插的證明。遊戲尺寸剪影可辨，口角、鼻尖極近拍仍有原模減面多邊形，待代表樣視覺驗收。未做真機效能測試。
- review/ 檔案為實際同一候選 GLB 的 Three.js / SwiftShader 軟體 WebGL 取樣：idle 96、joy_big 72 個實取影格，24fps 原速，正面、側面及正側合併版。390×844 正面裁圖是 1:1 畫面，待機白毛 y351–527，177px；非正式活動頁或實體手機。嘴部 0/0.5/1 比較為真實 morph 幾何；before/after 為 V1/V5，不是兩張生成圖。
- 原始 4K 素材與高模另以已提交 body-h35-4k/manifest.json 五分片還原。資料檔只作代表樣交接，不修改正式頁面。

## 可重製步驟

先串接 ../body-h35-4k/ 指定順序原模並校驗 SHA，再於可使用 Node.js 的環境安裝 @gltf-transform/core@4.5.1、@gltf-transform/functions@4.5.1、@gltf-transform/extensions@4.5.1、meshoptimizer@1.3.0；node simplify.mjs <RAW> rabbit_base.glb .0048 .025，另 node simplify.mjs <RAW> preview.glb .06 .025（實際 360 代理以當時 simplifier log 為準）。RABBIT_BASE=/abs/rabbit_base.glb RABBIT_PROXY=/abs/preview.glb blender -b -P build_rabbit.py。使用 blender -b -P qa.py 重驗實際 GLB。原始 BLEND 中可單獨啟用 NLA tracks idle / joy_big 播放；嘴部 morph 與 rig action 已同名合併為 GLB 兩動畫。rig_manifest.json 有 raw 骨點、動畫鍵值與分件資訊；qa_reimport.json 是逐格測量原始證據。review/final.html 與 capture_final.py 為 QA 可重跑來源，須自行提供 Three.js 及 MeshoptDecoder 函式庫；不送至正式站。

正式接手前先由中央／使用者對照兩段，再完成其餘動作、LOD/手機壓縮與正式活動整合。
