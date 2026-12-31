# REVIEW — android-skills

本文件記錄 `SanHsien/android-skills`（fork 自 `android/skills`）的安全掃描、程式碼審查、已修復項目與本地驗證證據。

## 1. 基準與狀態

- 類型：上游 Android 官方 skills 集合 fork（Apache-2.0 License）
- 上游基準 SHA：`c3391a1fd07434c7d4e4b34838cbca26e5f569d0`（PR watermark `326`，Issue watermark `327`）
- 維護腳手架與修復 commit：`d24168d`
- 全域安裝狀態：**未安裝**至任何本機 agent 全域目錄（僅作獨立 fork 與離線審查保存）。
- 範圍說明：50 個 `.kt` 檔屬於 skill 文件程式碼片段，無 Gradle build，故 CodeQL 僅掃描 `["python", "actions"]`；上游 `analyze.py` 與 `keep_radius_pb2.py` 僅有風格/protobuf 警示，為避免同步漂移保留原樣。

## 2. 安全掃描結果

### 2.1 `verify_agent_skill_pack_safety.py --pack`

- 結果：`[PASS]`（exit `0`；掃描 544 檔；`0 FAIL`、`0 UNSCANNED`、`17 REVIEW`）
- 人工複核 `REVIEW` 項目：
  - 1 筆為 `.git/hooks/pre-receive.sample:14`（Git 預設範例檔）。
  - 16 筆為良性的 Android 權限說明文件與 SQL 語法範例，無惡意命令或憑證外洩。

### 2.2 `SkillSpector`（`--no-llm --format json`）

- `issues`：`0` 筆，`max_issue_severity`：`NONE`，`execution_successful`：`true`
- 覆蓋率：`529 / 530`（`99.8%`，`partially_inspected_files: 1`，`entirely_uninspected_files: 0`）
- `analysis_completeness.status`：`partial`（本機 SkillSpector 虛擬環境缺少 `tree_sitter_javascript`、`tree_sitter_bash`、`semver` 等 analyzer 模組，計 26 項 `analyzer_load_error`）。
- `risk_assessment`：`score: 51`、`severity: HIGH`、`recommendation: DO_NOT_INSTALL`（係因前述 analyzer 未載入造成的保守評分，非實際偵測出惡意問題；本 repo 亦未安裝至任何全域目錄）。

## 3. 審查發現與修復

| ID | 嚴重度 | 檔案 | 問題描述 | 處置與狀態 |
| --- | --- | --- | --- | --- |
| AS-01 | High | `.github/workflows/create-release.yml`、`.github/workflows/update-skills.yml` | 上游排程與發布 workflow 未限定執行 repo，在 fork 上可能誤觸發 | 已於兩檔 job 層級加上 `if: github.repository == 'android/skills'` 守衛，並納入契約測試（`d24168d`，2026-12-31） |
| AS-02 | Low | `tests_fork/test_fork_tools.py` | 呼叫 `check_divergence.main()` 時誤吃 `unittest` `sys.argv`；未使用 `noqa`；2 處 `re.S`（`FURB167`） | 已改用 `mock.patch.object(sys, "argv", ["check_divergence.py"])`、移除無效 `noqa` 並將 `re.S` 改為 `re.DOTALL`（`d24168d`，2026-12-31） |
| AS-03 | Info | 維護腳手架與分歧管理 | 原 `README.md` 改名為 `README.en.md`，補齊中文 `README.md`、`FORK.md`、`docs/{UPSTREAM,DIVERGENCE,DECISIONS,DEVELOPMENT}.md`、`upstream_baseline.json`、canonical `check_upstream_updates.py`、`check_divergence.py`（含 `RENAME_ALIASES`）、`check_links.py`、`dev_check.ps1`、`ci.yml`、`codeql.yml`、`upstream-check.yml` | 已於 `d24168d` 完成（2026-12-31） |
| AS-04 | Medium | `.github/workflows/codeql.yml` | 初始 pin 的 `github/codeql-action` commit SHA 被截斷為 39 字元，導致遠端 CodeQL（run `52953756123`）失敗 | 已透過 `gh api` 取得完整 40 字元 SHA 並修正，未更動上游 `create-release.yml`/`update-skills.yml` SHA（`54cca69`，2026-12-31） |

## 4. 本地驗證結果（`d24168d`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`DEV CHECK PASSED`（exit `0`）
  - 維護文件連結：共 17 份維護文件，0 份缺檔。
  - 分歧登錄：4 個上游檔案分歧，4 個已登錄於 `docs/DIVERGENCE.md`（`OK`）。
- `python -m unittest discover -s tests_fork -v`（修正 `re.DOTALL` 後重跑）：`Ran 7 tests in 0.685s`、`OK`（涵蓋全部 JSON 解析、8 支 Python 腳本 `py_compile`、46 份 `SKILL.md` frontmatter 與相對連結、`.claude-plugin/plugin.json` 與 `.codex-plugin/plugin.json` 46/46 一致性、上游 workflow repo 守衛、連結與分歧檢查）。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork`：`All checks passed!`（exit `0`）。
- `PYTHONIOENCODING=cp1252` 連結檢查：exit `0`。

## 5. 遠端 CI 與安全告警（`54cca69`）

- `CI`（run `52954098714`）：`completed / success`（21s；`Skill contracts (windows-latest, py3.12)` 通過）。
- `CodeQL`（run `52954098938`）：`completed / success`（1m14s；`Analyze (python)`、`Analyze (actions)` 通過）。
- `Upstream check`（run `52953756196`）：`completed / success`（16s）。
- `code-scanning` open alerts：`0`；`dependabot` open alerts：`0`。
- 分支保護（`main`，`enforce_admins: false`）：已啟用 3 項必過 check contexts（`Skill contracts (windows-latest, py3.12)`、`Analyze (python)`、`Analyze (actions)`）。

## 6. 殘留風險與限制

- SkillSpector analyzer 缺失及 1 筆 `partially_inspected_files` 屬掃描器環境限制；若未來需取用特定 skill，應單獨針對該 skill 目錄補跑完整掃描。
- 上游 `.kt` 範例片段不經過 Gradle 編譯，僅保證 Markdown/frontmatter/相對連結與 Python/JSON 契約有效。
