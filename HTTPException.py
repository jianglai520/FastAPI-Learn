from fastapi import FastAPI, HTTPException

app = FastAPI()

# 需求：按 id 查询新闻 --> 1 - 6 如果不是抛出异常
@app.get("/news/{id}")
async def get_news(id: int):
    is_list = [1, 2, 3, 4, 5, 6]
    if id not in is_list:
        raise HTTPException(status_code = 404, detail = "您查找的新闻不存在")
    return {"id": id}