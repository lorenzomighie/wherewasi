from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.api import api_router
# from app.db.base import create_tables
import uvicorn

app = FastAPI(
    title="My Media Portal API",
    description="API per annotare serie TV e film preferiti",
    version="1.0.0",
    openapi_url="/api/v1/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix="/api/v1")

# @app.on_event("startup")  # Create database tables on startup TODO: soluzione temporanea, po si passa a Alembic
# async def startup_event():
#     await create_tables()

@app.get("/")
async def root():
    return {"message": "Welcome to My Media Portal API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# TODO /health/db

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True # TODO: Remove reload=True in production
    )