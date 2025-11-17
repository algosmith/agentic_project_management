'''
Project model representing a project entity in the system.
Stores project-level information including budget, dates, and status.
'''

from datetime import date
from decimal import Decimal
from enum import Enum
from typing import List, Optional

from sqlalchemy import Date, Numeric, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, UUIDMixin


class ProjectStatus(str, Enum):
    '''Enumeration of possible project statuses.'''
    PLANNING = 'planning'
    ACTIVE = 'active'
    ON_HOLD = 'on_hold'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'


class Project(Base, UUIDMixin, TimestampMixin):
    '''
    Project entity representing a project in the system.
    
    A project contains tasks, resources, and scheduling information.
    Projects can be organized in hierarchies (programs containing projects).
    '''
    
    __tablename__ = 'projects'
    
    # Basic Information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Dates
    start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    finish_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    baseline_start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    baseline_finish_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Financial
    budget: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 2), nullable=True)
    actual_cost: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    
    # Status & Priority
    status: Mapped[str] = mapped_column(String(20), default=ProjectStatus.PLANNING.value)
    priority: Mapped[int] = mapped_column(default=5)  # 1-10 scale
    
    # Hierarchy
    parent_project_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey('projects.id', ondelete='SET NULL'),
        nullable=True
    )
    
    # Owner
    owner_id: Mapped[str] = mapped_column(ForeignKey('users.id'), nullable=False)
    
    # Relationships
    tasks: Mapped[List['Task']] = relationship(
        'Task',
        back_populates='project',
        cascade='all, delete-orphan'
    )
    
    owner: Mapped['User'] = relationship('User', back_populates='projects')
    
    parent_project: Mapped[Optional['Project']] = relationship(
        'Project',
        remote_side='Project.id',
        back_populates='sub_projects'
    )
    
    sub_projects: Mapped[List['Project']] = relationship(
        'Project',
        back_populates='parent_project'
    )
    
    def __repr__(self) -> str:
        return f'<Project(id={self.id}, code={self.code}, name={self.name})>'

