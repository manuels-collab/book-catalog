from dotenv import load_dotenv
import os
from typing import List
from sqlalchemy import create_engine, URL, String, LargeBinary, Integer, MetaData, TIMESTAMP, ForeignKey, Enum
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, annotations, validates, relationship
load_dotenv()

connection_string = URL.create(
"mysql+mysqldb",
    port = os.getenv("DB_PORT"),
    password = os.getenv("DB_PASSWORD"),
    host = os.getenv("DB_HOST"),
    username = os.getenv("DB_USERNAME"),
    database = os.getenv("DB_NAME")
)
PROFILE_IMAGE_SIZE = 2 * 1024 * 1024

engine = create_engine(connection_string, echo=True)
class Base(DeclarativeBase):
    pass

class User(Base):

    __tablename__ = "user"
    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String(45), nullable=False)
    user_email: Mapped[str] = mapped_column(String(45), nullable=False, unique=True)
    profile_picture = mapped_column(LargeBinary(length=PROFILE_IMAGE_SIZE))
    role = mapped_column(Enum("Reader", "Author"), default="Reader")
    author_field: Mapped['Author'] =  relationship(back_populates="user_field")

    @validates("email")
    def validate_email(self, key, address):
        if "@" not in address:
            return ValueError("Invalid Email Address")
        return address

class Author(Base):

    __tablename__ = "author"
    author_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(45), nullable=False)
    last_name: Mapped[str] = mapped_column(String(45), nullable=False)
    sex = mapped_column(Enum("Male, Female"), default="Rather not say")
    description: Mapped[str] = mapped_column(String(1000), nullable=False)
    birth_year = mapped_column(TIMESTAMP)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.user_id"), unique=True)
    user_field: Mapped['User'] = relationship(back_populates="author_field")
    author_books: Mapped['books'] = relationship(back_populates="books_author")

class books(Base):

    __tablename__ = "books"

    book_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(1200))
    author: Mapped[int] = mapped_column(Integer, ForeignKey("author.author_id"))
    book = mapped_column(LargeBinary(length=PROFILE_IMAGE_SIZE*100))
    category = mapped_column(Enum("fiction", "Story Telling", "Drama", "Action"))
    books_author: Mapped['Author'] = relationship(back_populates="author_books")


Base.metadata.create_all(engine)