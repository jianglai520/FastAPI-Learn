from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 注册：用户名和密码 --> str
class User(BaseModel):
    username: str
    password: str

@app.post("/register")
async def register(user: User):
    return {"username": user.username, "message": "注册成功"}  # 不返回密码