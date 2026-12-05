"""
from FastAPI import Path， FastAPI
FastAPI 负责应用实例化
这个 Path 用于对路径参数（URL路径中的变量，如 /items/{items_id} 里的 item_id）进行额外的校验和元数据声明。
"""

from fastapi import FastAPI, Path

app = FastAPI()

@app.get("/book/{id}")
async def get_book(id: int = Path(..., gt = 0, lt = 101, description = "书籍id, 取值范围是1-100")):
    return {"id": id, "msg": f"这是第{id}本书"}


# 需求：查询书籍的作者，路径参数 name，长度范围 2-10
@app.get("/author/{name}")
async def get_name(name: str = Path(..., max_length = 10, min_length = 2)):
    return {"msg": f"这是{name}的信息"}