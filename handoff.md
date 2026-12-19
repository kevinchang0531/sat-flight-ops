# 交接檔（handoff.md）

> 任何 Agent、任何電腦接手前**必讀**；收工時**必更新**。本檔只放交接必需的精簡資訊，詳細脈絡放 Obsidian（專案/sat-flight-ops/專案工作流程.md）。

## ⏯️ 目前做到哪
> 📦 2026-12-16 以前的紀錄已歸檔 → [notes/歷史交接檔.md](notes/歷史交接檔.md) 第 1 批

### 2026-12-19
- 依 Kevin 逐頁提問，新增「按一下出現」的說明面板：
  - p8 多光譜波段（R/G/B/NIR/RE-1/RE-2）
  - p9 方向標示、引力≠向心力四軌跡、航海家 1 號與 RTG（第二下）
  - p10 拉格朗日點（第一下）→ 羅曼望遠鏡 L2（第二下）
  - p13 TLE 解讀（福衛八號 A 公開 TLE，編號遮蔽）
  - p20 「什麼時候用」加日常操作
  - p36 太空溫度尺、p38 Starlink 碰撞迴避、p46 為何 &lt; 1.5 Gbps、p47 伽瑪射線暴
- p3 加導讀報告下載 QR（`reports/index.html`、`images/qr_reports.png`）。
- 修正文字雲／投票「未知的題目」（GAS 樣板改 `<?!=`），deployment 更新到 @3；Kevin 手機實測送出成功。
- 清除試算表測試資料：文字雲、投票、成績皆已歸零（成績最後於 12-19 清空）。

### 2026-12-18
- p34 衛星電池 vs iPhone 18 Pro Max（18 Ah 為整組，Kevin 確認）、p36 MLI 組成、p37 Delta-V／HTP、p45 SAA 說明面板。

### 2026-12-17
- p13 GMT/UT1、p19 天線與追蹤方式、p22 CCSDS、p32 座標系圖、p35 ARO 全名（含 info10、報告 A/C）、p37 升軌噴口方向、p49 FS-8 資料；p43 改動已依 Kevin 要求還原。

## 🚦 目前狀態
- 簡報、圖表、報告、測驗皆已上線，網站與 repo 同步（最新內容 commit c9f387c）。
- 測驗後端：同一 deployment 已更新到 @3（網址與 QR Code 不變）；試算表成績 0 筆、文字雲與投票皆空。
- 說明面板多為 fragment，部分頁面要按兩下（p9、p10）。

## ➡️ 下一步
1. 上課前從頭播一次，確認各頁面板的點擊順序（特別是 p9、p10 兩段式面板）。
2. 上課前可到 CelesTrak 抓最新 FS-8A TLE 對照 p13（公開版仍須遮編號）。
3. 上課後依學生回饋修訂簡報或題目。

## ⚠️ 注意事項
- repo 公開：不放 FS-8 衛星識別碼、精確上行頻率；引用 FS-8 TLE 時遮蔽衛星編號與國際編號序號（Kevin 2026-12-19）。
- 外部資料（航海家、羅曼、Starlink、iPhone、太空溫度）都已在投影片與 `docs/素材摘要.md` 註明出處；p8 波段位置、p46 的 1.5 Gbps 硬體原因素材未載，不要自行補數字。
- p43「排程很擠」文字素材未佐證，Kevin 選擇保留。
- GAS 樣板在 `<script>` 內輸出 JSON 要用 `<?!= ?>`，用 `<?= ?>` 會被再加一層引號。
- 改 gas/ 後：`npx @google/clasp push`，再更新**同一個** deployment；改 infographics 後跑 `tools/shoot.py`；改報告 .md 後跑 `tools/md2docx.py`。

## 🕐 最後更新
- 時間：2026-12-19 14:11
- 更新者：Claude Code @ DESKTOP-7NBMRTL
- Git push：✅ 已推（b5e5057）
