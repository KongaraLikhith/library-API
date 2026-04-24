from fastapi import FastAPI,Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker,declarative_base
from models.database import * 

app = FastAPI(
    title="Library Management API",
    description="API for managing books, authors, and borrowing system",
    version="1.0.0")

database_url = "postgresql+asyncpg://postgres:chowdary2002@localhost:5432/library"

engine = create_async_engine(database_url)
async_session = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db():
    async with async_session() as session:
        yield session


@app.get("/health",description="Check the health of the database connection")
async def health_check(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(text("SELECT 'hi'"))
        print(result.scalar())
        return {"status": "ok database connection successful"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    
@app.get("/db_info",description="Get database information")
async def db_info(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(text(
            """SELECT 
                current_database() as database,
                current_user as user,
                version() as postgres_version,
                (SELECT count(*) FROM pg_stat_activity) as active_connections"""
                ))
        res = result.mappings().first()
        return {"database": res["database"], "user": res["user"], "postgres_version": res["postgres_version"], "active_connections": res["active_connections"]}
    except Exception as e:
        return {"status": "error", "message": str(e)}