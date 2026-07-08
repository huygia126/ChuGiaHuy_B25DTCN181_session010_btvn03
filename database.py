from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

url_database ="mysql+pymysql://root:123456@localhost:3306/fastapi"

engine = create_engine(url_database)

sessionlocation = sessionmaker(autoflush=False,autocomit=False,blind=engine)

Base = declarative_base()

def get_db():
    db = sessionlocation()
    try:
        yield db
    finally:
        db.close()



