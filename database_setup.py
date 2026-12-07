from fastapi import FastAPI  # Web 框架主类，创建应用实例
from sqlalchemy import DateTime, func, String, Float  #  Datetime是SQLAlchemy 的日期时间列类型，用于映射 MySQL 的datatime
# func是SQL函数生成器，func.now()会生成SQL里面的now()，用于给时间字段提供数据库端默认值。
from sqlalchemy.ext.asyncio import create_async_engine    # 用于创建异步书记库引擎
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from contextlib import asynccontextmanager

from datetime import datetime


# 1.创建异步引擎
ASYNC_DATABASE_URL = "mysql+aiomysql://root:123456@localhost:3306/fastapi_first?charset=utf8"
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo = True,   # 可选，输出 SQL 日志
    pool_size = 10,   # 连接池数量
    max_overflow = 20,    # 允许额外的连接数,所以最大并发连接数为 10 + 20 = 30
)


# 2.定义模型类：基类  + 表对应的模型类
# 基类：创建时间、更新时间；书籍表：id、书名、作者、价格、出版社
class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(DateTime, insert_default = func.now(), default = func.now, comment = "创建时间")
    updated_at: Mapped[datetime] = mapped_column(DateTime, insert_default = func.now(), default = func.now, onupdate = func.now(),  comment = "更新时间")

class Book(Base):
    __tablename__ = "book"

    id: Mapped[int] = mapped_column(primary_key = True, comment = "书籍id")
    bookname: Mapped[str] = mapped_column(String(255), comment = "书籍名称")
    author: Mapped[str] = mapped_column(String(255), comment = "作者")
    price: Mapped[float] = mapped_column(Float, comment = "价格")
    publisher: Mapped[str] = mapped_column(String(255), comment = "出版社")


# 3.定义函数建表 --> FastAPI 启动的时候调用建表的函数
async def create_tables():
    # 获取数据库异步引擎，创建事务 -- 建表
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)   # Base 模型类的元数据创建


# 4. lifespan 注册建表
"""
旧的写法 @app.on_event 时间处理器已经被官方启用，新的写法结构更安全，lifespan你用一个 async函数
配合 yield 把启动和关闭逻辑写在了一起。yield 之前的代码会在启动时运行，yield之后的代码在关闭时运行。
这样写在语法层面就绑定了资源的获取与释放，比分开写更不容易出错。
"""
@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield

app = FastAPI(lifespan=lifespan)