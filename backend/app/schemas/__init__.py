'''
Pydantic schemas package for request/response validation.
Contains all data transfer objects (DTOs) for API endpoints.
'''

from .project import ProjectCreate, ProjectUpdate, ProjectResponse, ProjectList
from .task import TaskCreate, TaskUpdate, TaskResponse, TaskList
from .resource import ResourceCreate, ResourceUpdate, ResourceResponse, ResourceList
from .conversation import ConversationCreate, MessageCreate, MessageResponse, ConversationResponse

__all__ = [
    'ProjectCreate',
    'ProjectUpdate',
    'ProjectResponse',
    'ProjectList',
    'TaskCreate',
    'TaskUpdate',
    'TaskResponse',
    'TaskList',
    'ResourceCreate',
    'ResourceUpdate',
    'ResourceResponse',
    'ResourceList',
    'ConversationCreate',
    'MessageCreate',
    'MessageResponse',
    'ConversationResponse',
]

