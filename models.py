import DateTime
from sqlalchemy import create_engine, String, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime  # Python's built-in datetime
from sqlalchemy import DateTime # SQLAlchemy's type
from sqlalchemy.sql import func # To use the database's internal clock

# 1. Setup the engine (using SQLite for this example)
engine = create_engine("sqlite:///example.db", echo=True)


# 2. Create a Base class for your models
class Base(DeclarativeBase):
    pass


# 3. Define your table as a class
class Expense(Base):
    __tablename__ = "user_expense"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30))
    amount: Mapped[float] = mapped_column(Float, default=0.0)
    category: Mapped[str] = mapped_column(String(50))
    date_created: Mapped[datetime] = mapped_column(DateTime, default=func.now())

