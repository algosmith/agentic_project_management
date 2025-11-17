'''
Pydantic schemas for Resource entity.
Defines request and response models for resource-related API endpoints.
'''

from decimal import Decimal
from typing import List, Optional

from pydantic import Field, EmailStr

from .base import BaseSchema, IDSchema, TimestampSchema


class ResourceBase(BaseSchema):
    '''Base schema with common resource fields.'''
    
    name: str = Field(..., min_length=1, max_length=255)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = None
    resource_type: str = Field('labor')
    max_units: float = Field(1.0, ge=0)
    cost_per_unit: Decimal = Field(Decimal('0'), ge=0)


class ResourceCreate(ResourceBase):
    '''Schema for creating a new resource.'''
    
    calendar_id: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department: Optional[str] = None


class ResourceUpdate(BaseSchema):
    '''Schema for updating an existing resource (all fields optional).'''
    
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    max_units: Optional[float] = Field(None, ge=0)
    cost_per_unit: Optional[Decimal] = Field(None, ge=0)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None


class ResourceResponse(ResourceBase, IDSchema, TimestampSchema):
    '''Schema for resource response with full details.'''
    
    calendar_id: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    department: Optional[str] = None


class ResourceList(BaseSchema):
    '''Schema for paginated list of resources.'''
    
    resources: List[ResourceResponse]
    total: int
    page: int
    page_size: int


class ResourceAssignmentCreate(BaseSchema):
    '''Schema for assigning a resource to a task.'''
    
    task_id: str
    resource_id: str
    units: float = Field(1.0, ge=0)
    budgeted_cost: Decimal = Field(Decimal('0'), ge=0)


class ResourceAssignmentResponse(ResourceAssignmentCreate, IDSchema, TimestampSchema):
    '''Schema for resource assignment response.'''
    
    actual_cost: Decimal

