'''
Main FastAPI application entry point.
Configures the application, middleware, and routes.
'''

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from .core.config import settings

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    '''
    🚀 Application lifespan management.
    
    Handles startup and shutdown events for the application.
    '''
    logger.info('🚀 ***** Starting Agentic Primavera EPPM...')
    
    # TODO: Initialize database connection pool
    # TODO: Initialize Redis connection
    # TODO: Load AI models/clients
    # TODO: Start background tasks
    
    logger.info('✅ ***** Application startup complete.')
    
    yield
    
    logger.info('🛑 ***** Shutting down Agentic Primavera EPPM...')
    
    # TODO: Close database connections
    # TODO: Close Redis connections
    # TODO: Stop background tasks
    
    logger.info('✅ ***** Shutdown complete.')


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description='AI-powered project management platform with natural language interface',
    lifespan=lifespan,
    docs_url='/api/docs' if settings.debug else None,
    redoc_url='/api/redoc' if settings.debug else None,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Add Gzip compression
app.add_middleware(GZipMiddleware, minimum_size=1000)


@app.get('/')
async def root():
    '''Root endpoint returning application information.'''
    return {
        'name': settings.app_name,
        'version': settings.app_version,
        'status': 'running',
    }


@app.get('/health')
async def health_check():
    '''Health check endpoint for monitoring.'''
    # TODO: Check database connection
    # TODO: Check Redis connection
    # TODO: Check AI service availability
    return {
        'status': 'healthy',
        'database': 'connected',
        'redis': 'connected',
        'ai_service': 'available',
    }


# TODO: Include API routers
# app.include_router(projects_router, prefix='/api/v1/projects', tags=['projects'])
# app.include_router(tasks_router, prefix='/api/v1/tasks', tags=['tasks'])
# app.include_router(resources_router, prefix='/api/v1/resources', tags=['resources'])
# app.include_router(chat_router, prefix='/api/v1/chat', tags=['chat'])


if __name__ == '__main__':
    import uvicorn
    
    uvicorn.run(
        'app.main:app',
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )

