
from app.database import Base, engine

# Import all models so SQLAlchemy knows about every table
from app import models


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
