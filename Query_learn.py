from fastapi import Query, FastAPI

app = FastAPI()

# 需求（查询参数）： 查询新闻 --> 分页, skip:跳过的记录数, limit：返回的记录数 10
@app.get("/news/news_list")
async def get_news_list(
        skip: int = Query(0, description = "跳过的记录数", lt = 100),  # Query类型注解
        # limit: int = 10  # Python 原生注解
        limit: int = Query(10, description = "返回的记录数")
):
    return {"skip": skip, "limit": limit}