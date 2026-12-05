from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/file")
async def get_file():
    path = "./Static/猫猫.png"
    return FileResponse(path)