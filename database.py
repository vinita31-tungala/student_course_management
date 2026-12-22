from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

url="mysql+pymysql://root:root@localhost:3306/scm"
engine=create_engine(url)
base=declarative_base()

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()