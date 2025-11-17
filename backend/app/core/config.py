'''
Application configuration management.
Loads settings from environment variables using Pydantic.
'''

from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    '''
    Application settings loaded from environment variables.
    
    Uses Pydantic for validation and type safety.
    Values can be overridden via .env file or environment variables.
    '''
    
    # Application
    app_name: str = 'Agentic Primavera EPPM'
    app_version: str = '1.0.0'
    debug: bool = False
    environment: str = 'production'
    
    # Server
    host: str = '0.0.0.0'
    port: int = 8000
    
    # Database
    database_url: str
    database_pool_size: int = 20
    database_max_overflow: int = 10
    
    # Redis
    redis_url: str = 'redis://localhost:6379/0'
    
    # Security
    secret_key: str
    jwt_algorithm: str = 'HS256'
    access_token_expire_minutes: int = 30
    
    # AI/LLM
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    llm_model: str = 'gpt-4'
    llm_temperature: float = 0.7
    llm_max_tokens: int = 2000
    
    # CORS
    cors_origins: List[str] = ['http://localhost:5173']
    
    # Logging
    log_level: str = 'INFO'
    log_format: str = 'json'
    
    # File Storage
    storage_type: str = 'local'
    aws_access_key_id: Optional[str] = None
    aws_secret_access_key: Optional[str] = None
    aws_s3_bucket: Optional[str] = None
    
    # Email
    smtp_host: Optional[str] = None
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    email_from: str = 'noreply@example.com'
    
    # Features
    enable_websocket: bool = True
    enable_background_tasks: bool = True
    
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='ignore'
    )


# Global settings instance
settings = Settings()

