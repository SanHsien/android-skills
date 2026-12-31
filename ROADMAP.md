# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-31` fork 自 `android/skills`（`c3391a1`，Apache-2.0，46 個技能，PR `326`，Issue `327`），完成採納前安全掃描、上游 workflow 防護、技能與 manifest 契約測試、Windows CI、CodeQL 與三水位上游追蹤；尚未安裝至全域 Agent 目錄。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審查上游新增 commit／PR／Issue | `Upstream check` 轉紅 | 更新 `docs/DECISIONS.md`、`docs/UPSTREAM.md` 與 `tools/upstream_baseline.json`；重跑契約測試與安檢 | 維護者 | `.github/workflows/upstream-check.yml` |
| 按需挑選單一技能接入 Android 專案 | 實際開發 Android App 遇到對應需求 | 僅複製指定技能，不整包覆蓋全域目錄 | 維護者 | `FORK.md` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 整包安裝 46 個技能至全域 Agent 目錄 | 嚴重膨脹常駐 skill context budget | 維護者明確指定並確認預算 |
| 在 fork 執行 `create-release.yml`／`update-skills.yml` | 僅適用上游 Google 維護機器人 | 永不 |

## 維護方式

自有 fork，直推 `main`（不對上游開 PR）。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
