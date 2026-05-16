from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager

# Import API routes
from app.api import webhooks, endpoints

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup tasks
    print("AXON AI Backend Starting up...")
    yield
    # Shutdown tasks
    print("AXON AI Backend Shutting down...")

app = FastAPI(
    title="AXON AI - Autonomous Revenue System",
    description="API for the AXON AI Agentic Backend",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration for the Next.js dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, set to Next.js domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(endpoints.router, prefix="/api")
app.include_router(webhooks.router, prefix="/api/webhooks")

@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
