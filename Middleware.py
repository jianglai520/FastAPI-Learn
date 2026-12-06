from fastapi import FastAPI

app = FastAPI()

# 装饰器，把一个 async 函数注册为 HTTP 中间件
# request:每次进入的请求对象
# call_next: 一个可调用对象，代表“后续处理链”
@app.middleware("http")
async def middleware1(request, call_next):
    print("中间件2开始")
    response = await call_next(request)
    print("中间件2结束")
    return response

@app.middleware("http")
async def middleware2(request, call_next):
    print("中间件1开始")
    response = await call_next(request)
    print("中间件1结束")
    return response

@app.get("/")
async def root():
    return {"message": "Hello world"}