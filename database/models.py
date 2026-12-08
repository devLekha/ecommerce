from sqlalchemy import Column, Integer, String, Sequence
from .productDB import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    category = Column(String)
    price = Column(Integer)
    rating = Column(Integer)
    stock = Column(Integer)

class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer, Sequence("user_id_seq", start=1), primary_key=True
    )
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    contact = Column(String)
    hash = Column(String, nullable=False)

#     CREATE SEQUENCE IF NOT EXISTS user_id_seq;

# SELECT setval(
#     'user_id_seq',
#     COALESCE((SELECT MAX(id) FROM users), 0) + 1,
#     false
# );

# ALTER TABLE users
# ALTER COLUMN id SET DEFAULT nextval('user_id_seq');