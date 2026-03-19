from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.core.config import settings
from api.routes import health, agents

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AgentDock - Deploy scalable AI agents with memory, tools, and background workers.",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health.router, tags=["health"])
app.include_router(agents.router, prefix="/api", tags=["agents"])

@app.get("/")
def root():
    return {
        "message": "Welcome to AgentDock API",
        "docs_url": "/docs",
        "health_check": "/health"
    }
