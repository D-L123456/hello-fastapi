# Implementation Plan: Issue #4 — GET /items

## Overview

在现有单文件 FastAPI 应用（`app/main.py`）中新增 Pydantic `Item` 模型、模块级示例数据与 `GET /items` 分页接口，并补充最小 `unittest` 测试覆盖默认返回、分页切片与非法参数 422。

## Architecture Decisions

- **数据来源**：模块级内存示例数据列表（`_ITEM_NAMES` → `ITEMS`），不引入数据库或外部存储。
- **分页参数**：`skip: int = Query(0, ge=0)`、`limit: int = Query(10, ge=1, le=100)`，与 FastAPI 官方教程约定一致。
- **响应模型**：`response_model=list[Item]`，`/docs` 与 OpenAPI schema 可展示字段与查询参数类型约束。
- **测试 seam**：以 HTTP 接口为唯一 seam（`TestClient` 调用 `/items`、`/`、`/health`、`/docs` 与 `/openapi.json`），不测内部实现细节。
- **零新增依赖**：仅使用已有 fastapi/pydantic，`requirements.txt` 不改动。

## Task List

### Phase 1: 契约（红）

- [ ] Task 1: 新增 `tests/test_items.py`（`unittest.TestCase` + `TestClient`），先写失败测试：默认返回 200 列表、默认 `limit=10`、`skip/limit` 切片、越界空列表、非法参数 422、`/docs` 与 OpenAPI 参数声明、既有两个接口回归。

### Checkpoint: Foundation

- [ ] `python3 -m unittest discover -s tests -p "test_*.py"` 收集到用例且失败（红）

### Phase 2: 实现（绿）

- [ ] Task 2: `app/main.py` 新增 `Item` 模型、示例数据与 `GET /items` 路由（含分页切片与参数校验）。

### Checkpoint: Core Features

- [ ] `python3 -m unittest discover -s tests -p "test_*.py"` → `Ran N tests, OK`（N>0）
- [ ] 手工核对 `/openapi.json` 中 `/items` 参数 schema（`integer`、`minimum`、`maximum`、`default`）

### Phase 3: 文档与交付

- [ ] Task 3: 补齐 `docs/issue-4/` 文档、Issue 评论告知、提交推送并创建 PR、A2A 通知 QA

### Checkpoint: Complete

- [ ] 所有验收标准满足，自审查（5 轴 + 开源前置增量检查）通过，PR 已创建

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| 本地 fastapi 版本（0.162.0）高于 requirements 锁定（0.111.0），行为差异 | Low | 仅使用两版本均支持的公开 API（`Query`/`BaseModel`/`response_model`），并在测试留痕中记录实际版本 |
| 示例数据条数影响默认 `limit=10` 可观测性 | Low | 模块级示例数据提供 15 条，使默认 `limit=10` 可被断言 |

## Open Questions

- 无