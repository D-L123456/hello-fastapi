"""Hello FastAPI —— 极简 FastAPI 服务"""
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Hello FastAPI", version="1.0.0")


class Item(BaseModel):
    id: int
    name: str


_SAMPLE_NAMES = (
    "Apple",
    "Banana",
    "Cherry",
    "Dorian",
    "Elderberry",
    "Fig",
    "Grape",
    "Honeydew",
    "Imbe",
    "Jackfruit",
    "Kiwi",
    "Lemon",
    "Mango",
    "Nectarine",
    "Orange",
)

ITEMS: list[Item] = [
    Item(id=index, name=name) for index, name in enumerate(_SAMPLE_NAMES, start=1)
]


@app.get("/")
def root():
    return {"message": "Hello, World!"}


@app.get("/health")
def health():
    return {"status": "ok", "service": "hello-fastapi"}


@app.get("/items", response_model=list[Item])
def list_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
) -> list[Item]:
    """返回示例列表数据，支持 skip/limit 分页。"""
    return ITEMS[skip : skip + limit]