from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Float, Date, DateTime
from sqlalchemy.dialects.postgresql import UUID, ENUM, JSONB
import uuid
from datetime import datetime, date
import enum


class Base(DeclarativeBase):
    pass

class Book_genre(enum.Enum):
    fiction = "Fiction"
    nonfiction = "Non-Fiction"
    science = "Science"
    history = "History"
    fantasy = "Fantasy"
    biography = "Biography"
    mystery = "Mystery"
    romance = "Romance"
    
class Book_status(enum.Enum):
    available = "Available"
    borrowed = "Borrowed"
    reserved = "Reserved"
    lost = "Lost"
    maintenance = "Maintenance"
    
class Book(Base):
    __tablename__ = "books"
    id : Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title : Mapped[str] = mapped_column(String(255), nullable=False)
    subtitle: Mapped[str | None] = mapped_column(String(255), nullable=True)
    author : Mapped[str] = mapped_column(String(255), nullable=False)
    publisher: Mapped[dict] = mapped_column(JSONB)
    published_date : Mapped[date] = mapped_column(Date, nullable=False) 
    genre : Mapped[Book_genre] = mapped_column(ENUM(Book_genre), nullable=False)
    status : Mapped[Book_status] = mapped_column(ENUM(Book_status), nullable=False, default=Book_status.available)
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now)
    pages: Mapped[int] = mapped_column(Integer)
    price: Mapped[float] = mapped_column(Float)
    

    