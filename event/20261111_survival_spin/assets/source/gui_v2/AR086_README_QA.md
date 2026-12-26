# AR-086 生存轉盤 GUI 升級｜第 1 步
## 交付與驗收邊界
2026-12-26，Games 基準 cfa0b76、CMS main 的現役 config/DS-01 與共用按鈕規格。三張原圖與三頁總覽、三張原生生成圖、原現況前後對照、同一第02頁的兩種結果狀態比較、設計調用紀錄與此檢查，共 11 檔。並非遊戲實裝、未修改程式或正式素材；待熊隊長認可後才做元件。
- 01：原 CMS IMG025 綠粉樓梯背景按原畫面中央裁切（來源750×1000，裁462×1000，輸出780×1688），IMG028 正式英文 Logo、IMG031 盤框、IMG032 盤柱、IMG023 指針、IMG001 Spin 按鈕、IMG026 舞台邊沿、七個原官方 SVG 獎項。音效鍵取來源同位置。現役守衛未延伸或生成於新稿；只在前後對照的歷史原截圖可見。舞台維持原有主景，原字標不重繪。既有 Floor 元件的遊戲中心模式示意 Floor 1（CMS 模式仍依原 hidden contract），Spins left 50。未新增功能。
- 盤面：config 實際 7 等角扇區（六獎項＋Try Again），中心 (390,780)，半徑 291，角度 51.428571°，首獎 Cash 888 正上，其餘原順序，保留原中心、輪框、指針、獎品圖示和數量。文字重新水平排寫，Deposit Bonus 獨立三行且不遮 icon。主鍵 SPIN 210×210。
- 快速／商城：IMG037／038 OFF/ON 原圖、IMG002 商城與 Auto 原底圖，Skip 採 IMG002 中性深色同形；按鍵 230×108、Shop 寬718×108（390寬為359×54 CSS px，與上方三按鍵全排同寬）。透明像素及中間拉伸採連續取樣，保留原兩側圓頭，已修正初稿垂直接縫。Shop 僅降階亮度，不改幾何。Fast 不單靠顏色，附 ON/OFF；頁面正式文案仍由程式排。
- 02：原畫面「One more spin! / Try Again / Got it」保留，以墨綠高門框、單一心形標誌、奶油重試鍵區分；原 IMG014 heart 圖示替換 AI provisional 心形。另附同一頁中獎候選：亮桃紅橫票根、原 IMG010 禮物、Mystery Gift、Claim Prize，較矮、輪廓及材質不同。AR086_result_states.png 是同頁狀態證據，非第4頁或元件正式交付。
- 03：從原主頁下段延續同位置操作，Fast ON，舞台邊沿下接原創墨綠格紋與遊戲秀票根資訊卡，原 Event Rules 三條與 My Prizes 行（Try Again / draw returned / 2026/12/25 12:40），上滑鍵沿原畫面，內文31px（390寬約15.5px）。語言、日期列、中獎跑馬燈按 AR091 要求不畫。
## 原生 GPT 生圖提示詞
01: Premium polished mobile game UI concept screenshot, vertical 780:1688 aspect; original fictional arcade game show SURVIVAL SPIN, no people, guards, masks, weapons, or movie/TV symbols. Hot pink & ink green #06231f, thick dark outlines, mint/blush geometric stair architecture and teal angled steel doorway. Blank logo placeholder, blank ticket floor status track with stair icon, large seven-sector wheel placeholder, small cream/pink physical ticket count, three broad pill touch targets, full-width lower-priority Shop, floor extends to bottom. No date, ticker or language row. No gold, no Broadway. Actual official stage/Logo/wheel/icon/states reinserted and exact screen geometry assembled.
02: Vertical result screen; fictional game show, no people/guards/masks/weapons/franchise; dark emerald, neon pink, ivory ticket paper, mint accents and thick black outline. Soft dimmed stage, centered portrait physical admission ticket shaped like a stepped industrial checkpoint gate, chamfered dark steel sides, perforated ticket edges and round notches, no gold theater frame. Dark emerald plaque/pink luminous stripe, warm pale ivory dot pattern, large provisional red heart, empty title/label area, single cream CTA; no text or numbers. Quiet retry, no confetti. Original heart and game text reinserted; provisional arrow removed; win variant uses bright shorter native03 ticket and original gift.
03: Vertical rules/records, no franchise/people/guards/masks/weapons; hot pink, ink-green, mint, warm ivory, black outline, thick molded ticket panels, perforations and stepped gate motifs. Blank carryover control row and full-width shop; dark emerald diagonal checker field, two full-width blank ticket cards, dark green/magenta stepped metal title plaques, ivory interiors, corner notches, stage floor trim. No words or numbers; original copy placed and controls restored. 
## QA / read-back
Native outputs 977×1610 ×3; final PNG 780×1688 ×3; board1500×1138; compare3000×1138; result states1020×1138. Reviewed each full-size output and board, fixed the initial Deposit label/icon overlap, Fast/Shop slice seams, result heart/retry-arrow residuals, heading centering & winner title fit. No guard/weapon/film identity in generated images or candidate pages; preserved official current stage artwork and all 7 existing prize icons. Source asset IDs and geometry are listed above; pixel matching cannot be asserted across different asset projections. Original file hashes below. Candidate is not actual H5 runtime, no phone or real-play test, no formal acceptance. Stage art only, no fee or generation of 3D. 
Later integration QA: authoritative CMS language contract, hub ja routing/fallback for control strings, 9→10→11 floor tracking, original same-width Shop and approved Fast state, result modal and all 7 sectors, mobile 320/390, desktop. No changes here.
## 交接給 Claude
先讀 Games AR-086、AR-091 與 CMS DS-01、event/shared/buttons/README.md。使用 art/gui-2026 上本資料夾總覽作美術方向，若尚未獲使用者認可不要拆元件或接入。02 兩狀態比較需保留差異，Floor 只沿用現有 slot，保留既有數值、玩法、原守衛正式檔（不新增新圖）、多語、按鈕同寬及 Fast OFF/ON 契約。不改程式／正式檔，不上線。

### Official transferred source SHA256 (decoded review PNG; not original WebP bytes)
- survival_spin_IMG001_btn-go.png f1f22abd0299072bdd67fb420811bfe86999abeb86bf72293224aaa7596e5eaa
- survival_spin_IMG002_btn-primary.png d7601f4812118337b6a06486925d878fc83e3acea573337fbd7058cd3bc14319
- survival_spin_IMG006_footer-deco.png d32dddbcfdc8a32af28e2af0546c9f97b00da67c761d9bf69d3c8af610c6c48b
- survival_spin_IMG007_icon-bonus.png 579b368cd931aaa51c03b5c1a97424a0d16489c0c32ef0fe26236b3034c3e06a
- survival_spin_IMG008_icon-cash.png c3b4aaee02a1e3e811cebd67081cd54f01c23900cbf54870f64fc387d0c8eb6a
- survival_spin_IMG009_icon-coin.png c4bfb8f04d459a3617390ac602d021c8a53b3d82463faa6d41e51d18546427cf
- survival_spin_IMG010_icon-gift.png 74d6052c9bce545c6aeb581f54e0270fc2ce80bb27282f3cf3c6d010ae74802a
- survival_spin_IMG011_icon-points.png bfa3a089e96ac3edf3cb180703918fd13d161a6aeb526d168a9b34d638d42f45
- survival_spin_IMG013_icon-spin.png 693d2c8455d99a4be8cdfcf34614a9ba73f772da6b976b0030ed9fa08ce29e22
- survival_spin_IMG014_icon-thanks.png 47f7b950392aaa3d4c5d7e72d533698bc2c1cf8c0e9692abbd274fdc5ce8dd26
- survival_spin_IMG023_pointer.png 73bbac4971afe6f44581fecace7db77ca443c26d8711bb396149539b544c9b18
- survival_spin_IMG025_stage-bg.png 305da416863d811d65074539f978e8e022ce3fb4166643380b2e27ecccc468fb
- survival_spin_IMG026_stage-floor.png c256a34b759a37b99a92adcb1751224601930bb510a545a6e3bfd38a7b1772f5
- survival_spin_IMG028_title-en.png 054f2d392a4ced6250a0b39af340db6da445a3fb969a96f11d9657c6015d229d
- survival_spin_IMG031_wheel-frame.png 16a79b343f7f3d7e557a300369f5173faf8dd080635bb221b1f808307f958b21
- survival_spin_IMG032_wheel-stand.png e37b20fdd5931775f3123bd5200971ce8dbf24f37d1c57bbe27d7df360723233
- survival_spin_IMG037_btn-quick.png 5062c809cefbec23a87a2295a211fe23f6d0add9926b442f29a183d3b59b2a3c
- survival_spin_IMG038_btn-quick-on.png d842c58aa84c82f9a8e59d19e663cfeb691920bdaa4bebad889b0535461eb769
