# 交接檔（handoff.md）

> 任何 Agent、任何電腦接手前**必讀**；收工時**必更新**。本檔只放交接必需的精簡資訊，詳細脈絡放 Obsidian（專案/sat-flight-ops/專案工作流程.md）。

## ⏯️ 目前做到哪
### 2026-12-16
- 完成全套教材：56 頁簡報、12 張資訊圖表、Bloom 導讀報告 ×3、10 題測驗＋文字雲＋投票。
- 公開版移除衛星識別碼與精確上行頻率後，部署到 https://kevinchang0531.github.io/sat-flight-ops/
- Kevin 已用手機實測測驗，試算表收到資料；專案初始化（L1–L3）完成。

## 🚦 目前狀態
- 簡報、圖表、報告、測驗皆可運行，已上線。
- 測驗後端：Apps Script 綁定試算表「衛星飛行操作｜測驗與課堂互動」，已授權、已部署（v1）。

## ➡️ 下一步
1. 上課前刪除試算表「成績」（以及「文字雲」「投票」）工作表中的 TEST0001 等測試資料。
2. 上課後依學生回饋修訂簡報或題目。

## ⚠️ 注意事項
- repo 公開：不要把 FS-8 衛星識別碼、精確上行頻率放回任何檔案。
- 技能預設的 Firebase 專案不能寫新集合，課堂互動改用 Apps Script（JSONP 讀結果）。
- 改 gas/ 後要更新同一個 deployment，否則 QR Code 失效；deploymentId 見本機 `gas/.clasp.json` 旁的 clasp list-deployments。
- 第 13 頁 TLE 範例字級偏小（小瑕疵，未修）。

## 🕐 最後更新
- 時間：2026-12-16 20:01
- 更新者：Claude Code @ DESKTOP-7NBMRTL
- Git push：✅ 已推
