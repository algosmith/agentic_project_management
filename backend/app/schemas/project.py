'''
Pydantic schemas for Project entity.
Defines request and response models for project-related API endpoints.
'''

from datetime import date
from decimal import Decimal
from typing import List, Optional

from pydantic import Field

from .base import BaseSchema, IDSchema, TimestampSchema


class ProjectBase(BaseSchema):
    '''Base schema with common project fields.'''
    
    name: str = Field(..., min_length=1, max_length=255)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = None
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    budget: Optional[Decimal] = Field(None, ge=0)
    priority: int = Field(5, ge=1, le=10)


class ProjectCreate(ProjectBase):
    '''Schema for creating a new project.'''
    
    owner_id: str
    parent_project_id: Optional[str] = None


class ProjectUpdate(BaseSchema):
    '''Schema for updating an existing project (all fields optional).'''
    
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    budget: Optional[Decimal] = Field(None, ge=0)
    status: Optional[str] = None
    priority: Optional[int] = Field(None, ge=1, le=10)


class ProjectResponse(ProjectBase, IDSchema, TimestampSchema):
    '''Schema for project response with full details.'''
    
    status: str
    actual_cost: Decimal
    owner_id: str
    parent_project_id: Optional[str] = None
    baseline_start_date: Optional[date] = None
    baseline_finish_date: Optional[date] = None


class ProjectList(BaseSchema):
    '''Schema for paginated list of projects.'''
    
    projects: List[ProjectResponse]
    total: int
    page: int
    page_size: int

