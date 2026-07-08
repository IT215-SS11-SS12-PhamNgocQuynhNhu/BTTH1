#Kết nối qua URL
#Tắt autocommit để bảo toàn dữ liệu
# mysql+pymysql://root:123456@host:3306/database_name

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'mysql+pymysql://root:123456@host:3306/parking_slots_db'
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit= False,bind=engine, autoflush=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    except:
        db.close()

Base =declarative_base()
    
