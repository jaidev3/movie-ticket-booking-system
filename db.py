from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv
# from models import User, Theater, Screen, Movie, Show, Booking 
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print("Database URL:", DATABASE_URL)
engine = create_async_engine(DATABASE_URL)

SessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False, future=True)

Base = declarative_base()

async def get_db():
    async with SessionLocal() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            raise e
        finally:
            await session.close()
            
async def init_db():
    async with engine.begin() as conn:
        
        # Import all your models here to create tables
        from models import Base  # assuming models.py contains your SQLAlchemy models
        await conn.run_sync(Base.metadata.create_all)