from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine
from. import config

database_url=config.setting.DATABASE_URL
engine=create_engine(database_url)
sessionlocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)


def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

base=declarative_base()


