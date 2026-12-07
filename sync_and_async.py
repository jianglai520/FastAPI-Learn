import time
from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get("/sync")
def func_sync():
    start = time.time()
    for i in range(10):
        time.sleep(1)
    end = time.time()
    return {"time": f'{end - start:.2f}s'}

@app.get("/async")
async def func_async():
    start = time.time()
    for i in range(10):
        await asyncio.sleep(1)
    end = time.time()
    return {"time": f'{end - start:.2f}s'}

# 测试
if __name__ == '__main__':
    print("sync 结果:", func_sync())
    print("async 结果:", asyncio.run(func_async()))

"""
结果出乎意料：
sync 结果: {'time': '10.00s'}
async 结果: {'time': '10.09s'}

看到这个结果我很惊讶，async不是异步它应该比sync快啊（这是我脑子里面最开始的想法）

为啥会这样？
因为这次测试只是简单的串行测试，根本测不出来异步的优势。

那异步到底"快"在哪？
打个比方：烧 10 壶水。
同步：烧开第 1 壶 → 再烧第 2 壶 → … → 10 壶。总时间 = 10 × 每壶时间。等待时你什么都干不了。
异步：同时把 10 壶都放上灶，等它们各自烧开。总时间 ≈ 1 壶时间。等待时你能去干别的。

所以异步真正快在：
"""