# 設計決策（Decisions）

## 2026-12-31：建立 `SanHsien/android-skills` 維護 fork

- **起點**：`android/skills@c3391a1fd07434c7d4e4b34838cbca26e5f569d0`（Apache-2.0、PR `326`、Issue `327`）。
- **上游 workflow 防護**：`create-release.yml` 與 `update-skills.yml` 雖已為 `workflow_dispatch`，仍補上 `if: github.repository == 'android/skills'`，防止在 fork 上誤跑推分支或發版。
- **CodeQL 語言矩陣**：僅啟用 `["python", "actions"]`；repo 內的 `.kt` 檔為技能範例片段，無 Gradle 建置入口，不啟用 `java-kotlin`。
- **不修改上游技能腳本**：ruff 在 `analyze.py`/`keep_radius_pb2.py` 僅回報風格與 protobuf 產生碼項目（無語法錯誤），保留上游原樣以降低同步衝突。

## 2026-12-31：自行修正四個上游已回報的錯誤

看過上游當天未結的 29 個 issue（沒有開放的 PR），以下在本 fork 仍存在，自行撰寫修正：

- issue 207、61：`android-cli` 的安裝指令照貼會失敗，而且要 agent 直接執行下載來的腳本。
- issue 311：Compose 的「可接受」範例其實仍違反該頁自己的規則。
- issue 223：刪除 Parcelable 規則在 Android 13 可能閃退。已對照 AOSP `android13-release` 與 `android14-release` 的 `Parcel.java`；沒有用裝置重現。

issue 207 的 R8 說明檔在目前版本已不存在。issue 241（測試技能可能讓 agent 改測試過關）是行為回報，沒有可以確定的文字錯誤，不改。其餘是功能建議或安裝方式。
