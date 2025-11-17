'''
Base Pydantic schemas with common fields.
Provides reusable base classes for all schemas.
'''

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    '''Base schema with common configuration.'''
    
    model_config = ConfigDict(
        from_attributes=True,
        use_enum_values=True,
        validate_assignment=True,
    )


class TimestampSchema(BaseSchema):
    '''Schema mixin for created_at and updated_at fields.'''
    
    created_at: datetime
    updated_at: datetime


class IDSchema(BaseSchema):
    '''Schema mixin for id field.'''
    
    id: str

