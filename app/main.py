from fastapi import FastAPI,Depends,Path,Query,Body,HTTPException
from sqlalchemy import text,select
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker,declarative_base
from models.database import * 
from models.pydantic_models import *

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
    
    
@app.post("/books", description="Create a new book entry in the library", response_model=Book_Response,status_code=201)
async def create_book(book: Book_Create, db: AsyncSession = Depends(get_db)):
    try:
        new_book = Book(
            title=book.title,
            subtitle=book.subtitle,
            author=book.author,
            publisher=book.publisher,
            published_date=book.published_date,
            genre=book.genre,
            pages=book.pages,
            price=book.price
        )
        db.add(new_book)
        await db.commit()
        await db.refresh(new_book)
        return new_book
    except Exception as e:
        await db.rollback()
        return {"status": "error", "message": str(e)}   
    
@app.get("/books/{book_id}", description="Get details of a specific book by its ID", response_model=Book_Response)
async def get_book(book_id: UUID =Path(description="ID of the Book") , db: AsyncSession = Depends(get_db)):
    result = await db.get(Book, book_id)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    return result

@app.get("/books", description="Get a list of all books in the library", response_model=list[Book_Response])
async def list_books(
    genre: Optional[BookGenre] = Query(None, description="Filter by genre"),
    status: Optional[BookStatus] = Query(None, description="Filter by status"),
    skip: int = Query(0, ge=0, description="Books to skip"),
    limit: int = Query(10, ge=1, le=100, description="Books per page"),db: AsyncSession = Depends(get_db)):
    try:
        query = select(Book)
        if genre:
            query = query.where(Book.genre == genre)
        if status:
            query = query.where(Book.status == status)
        result = await db.execute(query.offset(skip).limit(limit))
        return result.scalars().all()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))