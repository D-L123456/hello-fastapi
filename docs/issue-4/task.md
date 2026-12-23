# Task Breakdown: Issue #4 — GET /items

- [x] Task 1: 新增 `tests/test_items.py`（红测试）
  - Acceptance: 用例覆盖默认返回 200 列表、默认 `limit=10`、`skip/limit` 切片、越界空列表、非法参数 422、`/docs`/OpenAPI 类型声明、既有接口回归
  - Verify: `python3 -m unittest discover -s tests -p "test_*.py"` 收集到用例且失败（红）
  - Files: `tests/test_items.py`
  - Dependencies: None
  - Estimated scope: Small（1 文件）

- [x] Task 2: `app/main.py` 新增 `Item` 模型、示例数据与 `GET /items`
  - Acceptance: 返回 `list[Item]`；`skip: int = Query(0, ge=0)`、`limit: int = Query(10, ge=1, le=100)`；按 `skip/limit` 切片；不改动 `/` 与 `/health`
  - Verify: `python3 -m unittest discover -s tests -p "test_*.py"` → `Ran N tests, OK`（N>0）
  - Files: `app/main.py`
  - Dependencies: Task 1
  - Estimated scope: Small（1 文件）

- [x] Task 3: 文档与交付
  - Acceptance: `docs/issue-4/{spec,plan,task}.md` 落盘；Issue 评论告知；提交推送分支 `feat/issue-4`；创建 PR（base `main`）；A2A 通知 QA
  - Verify: `grape git-repo pulls get` 回读 PR；Issue 评论存在
  - Files: `docs/issue-4/spec.md`, `docs/issue-4/plan.md`, `docs/issue-4/task.md`
  - Dependencies: Task 2
  - Estimated scope: Small