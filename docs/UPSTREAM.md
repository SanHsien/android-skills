# 上游追蹤與同步（Upstream）

- 上游倉庫：`https://github.com/android/skills.git`
- 水位檔：`tools/upstream_baseline.json`（commit / PR / issue 三水位）
- 同步原則：`git merge --no-ff upstream/main`（不 rebase），留意保留兩支上游 workflow 的 repository guard。
- `upstream` 遠端已設 `push: no_push`。
