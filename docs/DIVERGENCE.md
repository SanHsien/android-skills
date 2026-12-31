# 分岔登記表（Divergence Registry）

本表與 `tools/check_divergence.py` 機械核對；凡自基準 commit 起修改或刪除之上游持有檔案皆須登記。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `README.md` | 上游英文 README | 改為繁中維護版 | 符合艦隊 README 慣例 | 內容變更同步評估至 `README.en.md` |
| `README.en.md` | （上游原名 `README.md`） | 由 `README.md` 移名保留 | 保存上游原文 | 以 `git diff upstream/main:README.md README.en.md` 比對 |
| `.github/workflows/create-release.yml` | 無 repo owner 限制 | 加上 `if: github.repository == 'android/skills'` | 防止在 fork 誤發版或寫回 main | merge 時保留 repo guard |
| `.github/workflows/update-skills.yml` | 無 repo owner 限制 | 加上 `if: github.repository == 'android/skills'` | 防止在 fork 誤拉上游包並自動開 PR | merge 時保留 repo guard |
