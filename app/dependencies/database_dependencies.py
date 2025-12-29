
from app.core.database import SessionLocal
from sqlalchemy.orm import sessionmaker
from app.core.database import engine
def get_db():
    try:
        Session = sessionmaker(bind=engine)
        session = Session()
        yield session
    finally:
        session.close()