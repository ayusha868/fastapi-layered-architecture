from fastapi import FastAPI
from .database import engine, Base
from .routers import items

# Generate database tables natively on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Enterprise Item Management API",
    description="A production-ready FastAPI codebase utilizing SQLAlchemy.",
    version="1.0.0"
)

# Include separate routing files
app.include_router(items.router)

@app.get("/")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}