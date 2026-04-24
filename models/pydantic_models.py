from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional,Annotated

from datetime import datetime, date
import enum
from uuid import UUID
from models.database import Book_genre as BookGenre, Book_status as BookStatus

class Book_Create(BaseModel):
    title: Annotated[str, Field(..., min_length=1,max_length=255,example = "The Great Gatsby")]
    subtitle : Annotated[Optional[str], Field(None, min_length=1,max_length=255, example = "A Novel")]
    author :  Annotated[str, Field(..., min_length=1,max_length=255, example = "F. Scott Fitzgerald")]
    publisher : Annotated[dict , Field(..., example = {"name": "Prentice Hall","year": 2008,"location": "USA"})]
    published_date : Annotated[date, Field(..., example = "1925-04-10")]
    genre :  Annotated[BookGenre, Field(..., example='Fiction')]
    pages : Annotated[int, Field(..., gt=0,le=10000, example = 180)]
    price : Annotated[float, Field(..., gt=0,le=10000, example = 10.99)]
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Clean Code",
                "subtitle": "A Handbook of Agile Software Craftsmanship",
                "author": "Robert C. Martin",
                "publisher": {
                    "name": "Prentice Hall",
                    "year": 2008,
                    "location": "USA"
                },
                "published_date": "2008-08-01",
                "genre": "Fiction",
                "pages": 464,
                "price": 39.99
            }
        }
    )
    
class Book_Response(Book_Create):
    id: UUID
    title: str
    subtitle: Optional[str]
    author: str
    publisher: dict
    published_date: datetime
    genre: BookGenre
    status: BookStatus
    pages: int
    price: float
    created_at: datetime
    updated_at: Optional[datetime]
    
    model_config = ConfigDict(from_attributes=True)