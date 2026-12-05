from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# 注册：用户名和密码 --> str
class User(BaseModel):
    username: str = Field(..., min_length = 2, max_length = 10, description = "用户名，长度要求：2-10")
    password: str = Field(min_length = 3, max_length = 15, description = "密码要求3-10位")

@app.post("/register")
async def register(user: User):
    return {"username": user.username, "message": "注册成功"}  # 不返回密码