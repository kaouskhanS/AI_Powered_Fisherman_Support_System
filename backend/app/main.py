import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router as api_router
from app.services.alerts import start_alert_loop


app = FastAPI(
    title="Fishing Spot Recommender API",
    description="""
    AI based fishing spot recommendation system.

    Features:
    - Fishing spot locations
    - Weather based prediction
    - Fish probability prediction
    - Species recommendation
    - Weather alerts
    """,
    version="1.0.0"
)



# -----------------------------
# CORS Configuration
# -----------------------------
app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "*"
    ],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ]

)



# -----------------------------
# Register API Routes
# -----------------------------
# routes.py already has /api prefix
app.include_router(api_router)



# -----------------------------
# Background Alert Service
# -----------------------------
@app.on_event("startup")
async def startup_event():

    print("Starting Fishing Alert Service...")

    app.state.alert_task = asyncio.create_task(
        start_alert_loop()
    )



@app.on_event("shutdown")
async def shutdown_event():

    print("Stopping Fishing Alert Service...")

    task = getattr(
        app.state,
        "alert_task",
        None
    )


    if task:

        task.cancel()

        try:
            await task

        except asyncio.CancelledError:

            pass



# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
async def root():

    return {

        "message":
        "Fishing Spot Recommender API is running",

        "docs":
        "/docs",

        "status":
        "healthy"

    }



# -----------------------------
# Server Health
# -----------------------------
@app.get("/health")
async def health():

    return {

        "status":
        "ok",

        "service":
        "Fishing Spot Recommender Backend"

    }