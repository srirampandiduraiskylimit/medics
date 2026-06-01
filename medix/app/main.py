# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI, APIRouter 
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.database import init_pool, close_pool
from app.routes import user_router
from app.routes import role_router
from app.routes import user_role_router
from app.routes import clinic_router
from app.routes import clinic_branch_router
from app.routes import department_router
from app.routes import staff_router
from app.routes import doctor_router
from app.routes import nurse_router
from app.routes import patient_router
# from app.core.init_db import init_db  # uncomment if you want DB init

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_pool()       # runs once on startup
    # await init_db()       # uncomment if you want DB init
    yield
    await close_pool()      # runs once on shutdown

app = FastAPI(title="Medix Management System", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_router = APIRouter(prefix="/api")
api_router.include_router(user_router.router)
api_router.include_router(role_router.router)
api_router.include_router(user_role_router.router)
api_router.include_router(clinic_router.router)
api_router.include_router(clinic_branch_router.router)
api_router.include_router(department_router.router)
api_router.include_router(staff_router.router)
api_router.include_router(doctor_router.router)
api_router.include_router(nurse_router.router)
api_router.include_router(patient_router.router)
app.mount("/media", StaticFiles(directory="media"), name="media")

app.include_router(api_router)



# -------------------------
# Optional: Health check
# -------------------------
@app.get("/health", tags=["Root"])
async def health_check():
    return {"status": "OK"}


# -------------------------
# Root endpoint
# -------------------------

@app.get("/")
def root():
    return {
        "message": "Medix Management System"
    }
