from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .database import engine, Base
from .routers import items


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Enterprise Item Management API",
    description="A production-ready FastAPI codebase utilizing SQLAlchemy.",
    version="1.0.0"
)

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Interceptors invalid payloads and strips away noisy internal processing errors"""
    return JSONResponse(
        status_code=422,
        content={
            "error": "Client Data Validation Failed",
            "details": [{"field": err["loc"][-1], "issue": err["msg"]} for err in exc.errors()]
        },
    )


app.include_router(items.router)


@app.get("/")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}