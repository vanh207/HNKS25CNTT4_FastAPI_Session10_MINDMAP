from fastapi import FastAPI
from database import Base, engine
from exception import register_exception_handlers
from routers.products import router as products_router
from routers.categories import router as categories_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

register_exception_handlers(app)

app.include_router(products_router)
app.include_router(categories_router)

@app.get("/")
def root():
    return {
        "statusCode": 200,
        "error": None,
        "message": "API Quản lý bán hàng Livestream đang chạy",
        "data": None
    }