from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.database import init_db, get_db
from routers.routes import router

# Initialize FastAPI app
app = FastAPI(
    title="Hospital ERP/HIS System",
    description="Complete Hospital Information System with Patient Management, Appointments, EHR, Billing, Pharmacy, Lab, and Staff Management",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api/v1")

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    print("Database initialized successfully!")

@app.get("/")
def root():
    return {
        "message": "Welcome to Hospital ERP/HIS System",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
