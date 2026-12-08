import uvicorn
from fastapi import FastAPI
from routers import products
from routers import users
from routers import payments

app = FastAPI()

app.include_router(products.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(payments.router, prefix="/api")

if __name__ == "__main__":
    # Note: Use the string "main:app" if you want to use reload=True
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
