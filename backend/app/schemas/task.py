'''
Pydantic schemas for Task entity.
Defines request and response models for task-related API endpoints.
'''

from datetime import date
from decimal import Decimal
from typing import List, Optional

from pydantic import Field

from .base import BaseSchema, IDSchema, TimestampSchema


class TaskBase(BaseSchema):
    '''Base schema with common task fields.'''
    
    name: str = Field(..., min_length=1, max_length=255)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = None
    duration: float = Field(0.0, ge=0)
    duration_type: str = Field('days')
    constraint_type: str = Field('ASAP')
    constraint_date: Optional[date] = None


class TaskCreate(TaskBase):
    '''Schema for creating a new task.'''
    
    project_id: str
    parent_task_id: Optional[str] = None
    calendar_id: Optional[str] = None


class TaskUpdate(BaseSchema):
    '''Schema for updating an existing task (all fields optional).'''
    
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    duration: Optional[float] = Field(None, ge=0)
    duration_type: Optional[str] = None
    constraint_type: Optional[str] = None
    constraint_date: Optional[date] = None
    percent_complete: Optional[float] = Field(None, ge=0, le=100)


class TaskResponse(TaskBase, IDSchema, TimestampSchema):
    '''Schema for task response with full details including calculated dates.'''
    
    project_id: str
    parent_task_id: Optional[str] = None
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    early_start: Optional[date] = None
    early_finish: Optional[date] = None
    late_start: Optional[date] = None
    late_finish: Optional[date] = None
    total_float: float
    free_float: float
    is_critical: bool
    percent_complete: float
    budgeted_cost: Decimal
    actual_cost: Decimal


class TaskList(BaseSchema):
    '''Schema for paginated list of tasks.'''
    
    tasks: List[TaskResponse]
    total: int
    page: int
    page_size: int


class DependencyCreate(BaseSchema):
    '''Schema for creating a task dependency.'''
    
    predecessor_id: str
    successor_id: str
    dependency_type: str = Field('FS')
    lag: float = Field(0.0)


class DependencyResponse(DependencyCreate, IDSchema, TimestampSchema):
    '''Schema for dependency response.'''
    pass

