from database.productDB import engine, Base
from database.models import Product, User

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")