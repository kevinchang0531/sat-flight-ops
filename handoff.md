# 交接檔（handoff.md）

> 任何 Agent、任何電腦接手前**必讀**；收工時**必更新**。本檔只放交接必需的精簡資訊，詳細脈絡放 Obsidian（專案/sat-flight-ops/專案工作流程.md）。

## ⏯️ 目前做到哪
### 2026-12-16
- 完成全套教材：56 頁簡報、12 張資訊圖表、Bloom 導讀報告 ×3、10 題測驗＋文字雲＋投票；去敏感後部署 https://kevinchang0531.github.io/sat-flight-ops/
- Kevin 手機實測測驗成功；之後已刪除試算表測試列（統計歸零）。專案初始化 L1–L3 完成。
- 依 Kevin 回饋修訂：
  - 第 7 頁：改依 TASA 簡介簡報（2026-12-08），1991–2025 年表＋台灣太空發展計畫（2019–2031）。
  - 第 9 頁：衛星繞地球 SVG 動畫（12 秒一圈，速度／引力箭頭跟著轉）。
  - 第 11 頁：點一下出現週期公式推導框 T＝2π√(r³/μ)，含 μ＝GM 說明。
  - 第 13 頁：補 IERS 與六個軌道根數（i、Ω、e、ω、M、n）白話說明。
  - 海外支援站更正：南極改 TROLL、加瑞典 Kiruna（第 16、20 頁、info03/07、導讀報告 B、測驗題）。

## 🚦 目前狀態
- 簡報、圖表、報告、測驗皆可運行，已上線；網站與 repo 同步。
- 測驗後端：Apps Script 綁定試算表「衛星飛行操作｜測驗與課堂互動」，同一 deployment 已更新到 @2（網址與 QR Code 不變），成績 0 筆。

## ➡️ 下一步
1. 上課前把簡報從頭播一次（特別是第 9 頁動畫、第 11 頁推導框的點擊）。
2. 若上課前又做測試，記得再清空試算表測試列。
3. 上課後依學生回饋修訂簡報或題目。

## ⚠️ 注意事項
- repo 公開：不要把 FS-8 衛星識別碼、精確上行頻率放回任何檔案。
- 海外站以 Kevin 更正為準（TROLL、Kiruna），原始參考資料寫的 McMurdo 已不用。
- 改 gas/ 後：`npx @google/clasp push`，再 `create-deployment -i <同一個 deploymentId>`，QR Code 才不會失效。
- 改 infographics/*.html 後要跑 `python -I tools/shoot.py NN` 重截圖；改導讀報告 .md 後跑 `python -I tools/md2docx.py`。

## 🕐 最後更新
- 時間：2026-12-16 21:55
- 更新者：Claude Code @ DESKTOP-7NBMRTL
- Git push：✅ 已推
