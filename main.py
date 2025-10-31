from fastapi import FastAPI
import uvicorn
from db import init_db

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
# Include your routers here
# app.include_router(user_router)
# app.include_router(movie_router)
# app.include_router(booking_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)