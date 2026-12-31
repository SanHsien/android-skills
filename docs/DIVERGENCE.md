# 分岔登記表（Divergence Registry）

本表與 `tools/check_divergence.py` 機械核對；凡自基準 commit 起修改或刪除之上游持有檔案皆須登記。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `README.md` | 上游英文 README | 改為繁中維護版 | 符合艦隊 README 慣例 | 內容變更同步評估至 `README.en.md` |
| `README.en.md` | （上游原名 `README.md`） | 由 `README.md` 移名保留 | 保存上游原文 | 以 `git diff upstream/main:README.md README.en.md` 比對 |
| `.github/workflows/create-release.yml` | 無 repo owner 限制 | 加上 `if: github.repository == 'android/skills'` | 防止在 fork 誤發版或寫回 main | merge 時保留 repo guard |
| `.github/workflows/update-skills.yml` | 無 repo owner 限制 | 加上 `if: github.repository == 'android/skills'` | 防止在 fork 誤拉上游包並自動開 PR | merge 時保留 repo guard |
| `devtools/android-cli/SKILL.md` | 安裝指令的管線與 `&&` 前多了反斜線，照貼會失敗；要求 agent 直接安裝 | 還原可執行的指令；改成告知使用者、由使用者決定 | 上游 issue 207、61 | 上游修好指令且不再要求直接安裝時，改回上游版本 |
| `jetpack-compose/jetpack-compose-performance/references/android/develop/ui/compose/performance/backwards-write.md` | 標為「可接受」的範例仍在組合期間寫入狀態 | 換成在 `onClick` 寫入的正確範例 | 上游 issue 311 | 上游修正後改回上游版本 |
| `performance/r8-analyzer/references/inspect-rules.md` | 建議刪除全部 Parcelable 規則，沒有提到 API 33 | 補上刪除前要檢查的讀取方式與替代做法 | 上游 issue 223，已對照 Android 13／14 原始碼 | 上游補上警告後改回上游版本 |
