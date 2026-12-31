# AGENTS.md

本倉庫是 `SanHsien/android-skills`（fork 自 `android/skills`，Apache-2.0），收錄 Google Android 官方開源技能包。

## 硬性邊界

- 僅對 `SanHsien/android-skills` 推送或開 PR，禁止對上游開 PR。
- 維護層不直接修改上游技能正文內容；若必須修改上游持有檔案，須同步登記 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。
- `tools/check_upstream_updates.py` 為艦隊正本，勿就地改寫。
- 後續工作集中記於 [`ROADMAP.md`](ROADMAP.md)。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```
