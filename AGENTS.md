# 衛星飛行操作｜衛星科技與工程導論（專案藍圖）

> 本檔為跨 Agent 通用的專案藍圖（AGENTS.md 開放標準）。任何 Agent 的每個 session 都應先讀本檔＋`handoff.md`。

## 專案簡介
大學課程「衛星科技與工程導論」中「衛星飛行操作」單元（3 小時）的授課教材：Reveal.js 互動簡報（TASA 簡報風格）、每個重點一張資訊圖表、Bloom 認知層次導讀報告、10 題線上測驗（掃 QR Code 作答，學號與成績寫入 Google 試算表）。

## 關鍵時程
<!-- 上課日期待補 -->

## 目標與路線圖
- [x] 參考資料盤點（上層資料夾 18 份 FS-8 訓練教材）→ `docs/素材摘要.md`
- [x] 56 頁授課簡報（`index.html`）
- [x] 12 張資訊圖表（`infographics/`）
- [x] Bloom 導讀報告 A/B/C（`reports/`，MD＋Word）
- [x] 測驗、文字雲、投票後端（`gas/`，Apps Script 綁定試算表），已實測
- [x] 部署 GitHub Pages（公開版已移除敏感操作細節）
- [x] 上課前清空試算表測試資料
- [x] 依 Kevin 逐頁回饋補說明面板與 QR（2026-12-17～19）
- [ ] 課後依學生回饋修訂

## 資料夾結構
```
index.html            授課簡報（56 頁）
assets/               tasa.css（TASA 配色與資訊圖表版型）、deck.css（投影片版面）
images/               TASA 標誌、章節底圖（gpt-image-2）、QR Code（測驗、文字雲、投票、qr_reports.png 導讀報告下載）
infographics/         info01–12：HTML 原稿＋PNG
reports/              導讀報告 A 基礎／B 進階／C 挑戰（.md＋.docx）；index.html 手機下載頁
gas/                  Apps Script：Code.js、quiz/wc/poll.html、appsscript.json（.clasp.json 不進 git）
docs/素材摘要.md       教材唯一事實來源
notes/歷史交接檔.md    handoff.md 歸檔
tools/                shoot.py（圖表截圖）、shoot_deck.py（逐頁截圖檢查）、md2docx.py、info-template.html
```

## 同步層級（本專案初始化至第 3 層級）

| 層級 | 平台 | 位置 | 讀取時機 |
|------|------|------|---------|
| L1 | 本地（雲端硬碟資料夾） | `AGENTS.md`＋`handoff.md` | 每個 session |
| L2 | GitHub | kevinchang0531/sat-flight-ops（**公開**，供 GitHub Pages） | 指定時 |
| L3 | Obsidian | 專案/sat-flight-ops/專案工作流程.md | 有需要時 |

## 工作約定
- 任何 Agent、任何電腦：**開工先讀 `handoff.md`，收工必更新 `handoff.md`**
- 修改共用檔案前先讀最新內容，避免覆蓋其他 Agent 的變更
- 所有回應與文件使用繁體中文
- 教材數字只用 `docs/素材摘要.md` 有的，不自行補數據
- 改 `infographics/*.html` 後要跑 `python -I tools/shoot.py NN` 重新截圖
- 改 `gas/` 後：`npx @google/clasp push`，再更新**同一個** deployment（QR Code 才不用換）

## 安全與隱私（不可違反）
- **本 repo 是公開的**：不放 FS-8 衛星識別碼、精確上行頻率等敏感操作細節（Kevin 2026-12-16 決定）；引用 FS-8 公開 TLE 時遮蔽衛星編號與國際編號序號，只留軌道根數（Kevin 2026-12-19 決定）
- **不把 API key、密碼、憑證寫進 repo**；`gas/.clasp.json` 已列入 `.gitignore`
- 學生資料只存學號與成績於 Google 試算表，不進 repo
