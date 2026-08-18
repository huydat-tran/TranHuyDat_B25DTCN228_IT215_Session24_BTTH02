from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.order_router import router as order_router

app = FastAPI()

allowed_origins = ["https://driver.flashmove.io", "https://driver.flashmove.io"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Content-Type", "X-Role-Identity"],
)

app.include_router(order_router, prefix="/api/v1/orders", tags=["Orders"])


@app.get("/")
def root():
    return {"message": "FlashMove Logistics API is running"}
