from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from core.config import settings


engine = create_engine(settings.DATABASE_URL)
session = sessionmaker(autoflush=False, autocommit=False, bind=engine)