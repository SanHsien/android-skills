# 設計決策（Decisions）

## 2026-12-31：建立 `SanHsien/android-skills` 維護 fork

- **起點**：`android/skills@c3391a1fd07434c7d4e4b34838cbca26e5f569d0`（Apache-2.0、PR `326`、Issue `327`）。
- **上游 workflow 防護**：`create-release.yml` 與 `update-skills.yml` 雖已為 `workflow_dispatch`，仍補上 `if: github.repository == 'android/skills'`，防止在 fork 上誤跑推分支或發版。
- **CodeQL 語言矩陣**：僅啟用 `["python", "actions"]`；repo 內的 `.kt` 檔為技能範例片段，無 Gradle 建置入口，不啟用 `java-kotlin`。
- **不修改上游技能腳本**：ruff 在 `analyze.py`/`keep_radius_pb2.py` 僅回報風格與 protobuf 產生碼項目（無語法錯誤），保留上游原樣以降低同步衝突。
