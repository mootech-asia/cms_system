# AR-083 聖誕星願｜獨立 GUI 元件交接
熊隊長已認可 V1 視覺方向。先 fetch 最新 CMS art/gui-2026；不 force push，不覆蓋正式檔。
48 張候選獨立元件＋5 原生透明母圖＋兩張審稿圖及 QA/提示詞已放 event/20261204_christmas_star/assets/source/gui_v2/。詳細用途、尺寸、語意和原程式對應請讀 AR083_COMPONENTS_README_v1.md 與 DESIGN_SYSTEM.md 第 8 節。
- 保護原始聖誕樹、角色、Logo、十二禮物點位、抽獎機率與正式聲音；只改視覺。七款獎品使用本活動獨立檔，禁止動其他活動共用圖。
- 先做預覽分支，按需縮圖/WebP、9-slice。控制文字全部程式排。保留左側雙繩吊牌及角色動作、實際點擊區與流程。
- Chrome 320/390/桌機，EN/KO/TH 與適用語系；遊戲測試只能用測試資料，不花真實抽獎資源；提供同頁前後實機截圖，使用者確認後才上正式版。
- GPT ImageGen 真透明母圖；Pillow/NumPy/SciPy 技術切圖與狀態衍生；未用付費第三方服務。原稿檢查通過但沒有實機測試。
## 接入補充：必須沿用動態掌緣與分頁
保留現行 tree.js 的 syncRewardRopes()，其 --cs-reward-space 依角色實際左手掌安全邊界計算，--cs-rope-length 依舞台與牌框實際 bounds；在 resize 和顯示結果時更新。換圖時勿固定死掛牌寬度或繩長。在短 320/390 視窗及女孩伸手動畫期間量測，不只測待機。
renderModal() 的 results[resultIndex] 才是當前結果。tierOf(slot) 只是樹的裝飾位置分層，勿拿它判定大獎；依既有當前 award 語意選 ordinary/grand，無明確等級用普通，不新增門檻。含混合批次、首末分頁、領取與不重扣次，保留 Game Center 不同獎池/共用圖示路徑、preload 失敗 fallback。使用者另要求把已完成聖誕妹 3D 模型與升級 GUI 一起交接，讀 AR084_COMPONENTS_HANDOFF.md 第3、4點，依模型對話最新 manifest，勿拿舊代表樣或高模當正式檔，不額外扣點。
