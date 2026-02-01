from fastapi import FastAPI
from uvicorn import run
from routers.router import api_router
from database import Model, engine
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    print("Database is ready")
    yield
    print("Server shutdown")

app = FastAPI(lifespan=lifespan)
app.include_router(router=api_router)

if __name__ == "__main__":
    run(app="main:app", host="127.0.0.1", port=8000, reload=True)