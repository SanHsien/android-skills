# Android Skills（Windows 維護 Fork）

[English Upstream README](README.en.md) · 繁體中文

本倉庫 fork 自 Google Android 團隊開源的 [`android/skills`](https://github.com/android/skills)（Apache-2.0，起點 `c3391a1`，共 46 個官方技能），供 Android 開發防幻覺參考與本艦隊維護使用。

## 本 Fork 維護範圍

- 為上游 `.github/workflows/create-release.yml` 與 `update-skills.yml` 補上 `if: github.repository == 'android/skills'` 防護，避免在 fork 上誤觸發或消耗額度。
- 新增 `tests_fork/test_fork_tools.py`：自動驗證全部 46 個 `SKILL.md` 的 frontmatter 完整性、相對連結無斷鏈、JSON manifest 與磁碟目錄完全一致、以及所有 `.py` 腳本語法編譯通過。
- 補齊 Windows CI、CodeQL、Dependabot 與三水位上游追蹤；**尚未安裝至任何全域 Agent 目錄**。

## 相關文件

- [`FORK.md`](FORK.md) ｜ [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md) ｜ [`docs/DECISIONS.md`](docs/DECISIONS.md) ｜ [`ROADMAP.md`](ROADMAP.md) ｜ [`REVIEW.md`](REVIEW.md)

## 授權

沿用上游 [Apache License 2.0](LICENSE.txt)。
