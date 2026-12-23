# Spec: Issue #4 — 接口开发（GET /items）

## Objective

为极简 FastAPI 服务新增 `GET /items` 接口，返回示例列表数据，并提供查询参数类型声明与校验。

- 价值：补齐示例数据访问接口，体现 FastAPI 的类型声明、自动校验与 `/docs` 文档能力。
- 用户：调用该服务的开发者与 API 使用方。
- 成功标准：`GET /items` 返回 200 及示例列表；非法查询参数返回 422；`/docs` 正确展示参数类型声明。

## Tech Stack

- Python 3.12、FastAPI（requirements.txt 锁定 `fastapi==0.111.0`）、Pydantic（随 FastAPI 提供）
- 测试：标准库 `unittest` + `fastapi.testclient.TestClient`（本地已安装 httpx）

## Commands

```bash
# 运行（开发）
uvicorn app.main:app --reload --port 8000

# 测试（验收命令）
python3 -m unittest discover -s tests -p "test_*.py"
```

## Project Structure

```
app/main.py          → FastAPI 应用（路由、Pydantic 模型、示例数据）
tests/test_items.py  → 新增接口与参数校验测试
docs/issue-4/        → 本次需求文档 / 方案 / 任务拆解
```

## Code Style

单文件极简风格，模块级定义模型与示例数据；路由返回类型标注清晰。

```python
class Item(BaseModel):
    id: int
    name: str


@app.get("/items", response_model=list[Item])
def list_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
) -> list[Item]:
    return ITEMS[skip : skip + limit]
```

## Testing Strategy

- 框架：`unittest`（可被 `unittest discover` 与 `pytest` 同时收集）
- 位置：`tests/test_items.py`
- 覆盖：默认返回、分页切片、越界分页、非法参数 422、`/docs` 参数类型声明、既有 `/` 与 `/health` 回归

## Boundaries

- Always: 编码前写测试（红→绿）；改动仅限 `app/main.py`、`tests/`、`docs/issue-4/`；不改动 `/` 与 `/health` 行为
- Ask first: 新增第三方依赖、修改 `requirements.txt`、变更架构
- Never: 接数据库 / 增删改接口 / 认证限流；提交无关文件或敏感信息

## Success Criteria

- [ ] `GET /items` 返回 200 与 JSON 列表（`id`、`name` 字段）
- [ ] `skip` 默认 0（`>=0`）、`limit` 默认 10（`1~100`），支持切片
- [ ] 非法参数（负 `skip`、`limit=0`、`limit=101`、非整数）返回 422
- [ ] `/docs`（OpenAPI）正确展示 `/items` 的查询参数类型声明
- [ ] 既有接口行为不变，全部测试通过

## Open Questions

- 无