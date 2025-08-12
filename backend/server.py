from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
import logging
from pathlib import Path

# Import database connection
from database import connect_to_mongo, close_mongo_connection

# Import route modules
from routes import projects, templates, contact, admin

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await connect_to_mongo()
    logger.info("🚀 Portfolio backend started successfully")
    yield
    # Shutdown
    await close_mongo_connection()
    logger.info("👋 Portfolio backend shutdown complete")

# Create the main app with lifespan events
app = FastAPI(
    title="Portfolio Musical API",
    description="API para portfólio de designer gráfico musical",
    version="1.0.0",
    lifespan=lifespan
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Health check endpoint
@api_router.get("/")
async def root():
    return {
        "message": "Portfolio Musical API is running! 🎵",
        "status": "healthy",
        "version": "1.0.0"
    }

# Include all route modules
api_router.include_router(projects.router)
api_router.include_router(templates.router)
api_router.include_router(contact.router)
api_router.include_router(admin.router)

# Include the API router in the main app
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Additional endpoints for testing
@api_router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "message": "API is running properly",
        "endpoints": {
            "projects": "/api/projects",
            "templates": "/api/templates", 
            "contact": "/api/contact",
            "admin": "/api/admin"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )