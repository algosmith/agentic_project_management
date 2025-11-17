'''
Task and TaskDependency models for project activities.
Manages task information, scheduling data, and dependencies between tasks.
'''

from datetime import date
from decimal import Decimal
from enum import Enum
from typing import List, Optional

from sqlalchemy import Boolean, Date, Float, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, UUIDMixin


class ConstraintType(str, Enum):
    '''Task constraint types for scheduling.'''
    ASAP = 'ASAP'  # As Soon As Possible
    ALAP = 'ALAP'  # As Late As Possible
    MSO = 'MSO'    # Must Start On
    MFO = 'MFO'    # Must Finish On
    SNET = 'SNET'  # Start No Earlier Than
    SNLT = 'SNLT'  # Start No Later Than
    FNET = 'FNET'  # Finish No Earlier Than
    FNLT = 'FNLT'  # Finish No Later Than


class DurationType(str, Enum):
    '''Duration measurement units.'''
    HOURS = 'hours'
    DAYS = 'days'


class DependencyType(str, Enum):
    '''Types of task dependencies.'''
    FS = 'FS'  # Finish-to-Start
    FF = 'FF'  # Finish-to-Finish
    SS = 'SS'  # Start-to-Start
    SF = 'SF'  # Start-to-Finish


class Task(Base, UUIDMixin, TimestampMixin):
    '''
    Task/Activity entity representing a project task.
    
    Contains scheduling information calculated by CPM algorithm,
    resource assignments, and dependency relationships.
    '''
    
    __tablename__ = 'tasks'
    
    # Basic Information
    project_id: Mapped[str] = mapped_column(ForeignKey('projects.id', ondelete='CASCADE'), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    code: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Duration
    duration: Mapped[float] = mapped_column(Float, default=0.0)
    duration_type: Mapped[str] = mapped_column(String(10), default=DurationType.DAYS.value)
    
    # Scheduled Dates (User-set or calculated)
    start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    finish_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # CPM Calculated Dates
    early_start: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    early_finish: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    late_start: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    late_finish: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Float & Critical Path
    total_float: Mapped[float] = mapped_column(Float, default=0.0)
    free_float: Mapped[float] = mapped_column(Float, default=0.0)
    is_critical: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Progress
    percent_complete: Mapped[float] = mapped_column(Float, default=0.0)
    
    # Constraints
    constraint_type: Mapped[str] = mapped_column(String(10), default=ConstraintType.ASAP.value)
    constraint_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Hierarchy
    parent_task_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey('tasks.id', ondelete='CASCADE'),
        nullable=True
    )
    
    # Calendar
    calendar_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey('calendars.id', ondelete='SET NULL'),
        nullable=True
    )
    
    # Financial
    budgeted_cost: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    actual_cost: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    
    # Relationships
    project: Mapped['Project'] = relationship('Project', back_populates='tasks')
    
    calendar: Mapped[Optional['Calendar']] = relationship('Calendar')
    
    parent_task: Mapped[Optional['Task']] = relationship(
        'Task',
        remote_side='Task.id',
        back_populates='sub_tasks'
    )
    
    sub_tasks: Mapped[List['Task']] = relationship(
        'Task',
        back_populates='parent_task'
    )
    
    predecessors: Mapped[List['TaskDependency']] = relationship(
        'TaskDependency',
        foreign_keys='TaskDependency.successor_id',
        back_populates='successor'
    )
    
    successors: Mapped[List['TaskDependency']] = relationship(
        'TaskDependency',
        foreign_keys='TaskDependency.predecessor_id',
        back_populates='predecessor'
    )
    
    resource_assignments: Mapped[List['ResourceAssignment']] = relationship(
        'ResourceAssignment',
        back_populates='task',
        cascade='all, delete-orphan'
    )
    
    def __repr__(self) -> str:
        return f'<Task(id={self.id}, code={self.code}, name={self.name})>'


class TaskDependency(Base, UUIDMixin, TimestampMixin):
    '''
    Task dependency relationship (predecessor-successor).
    
    Defines the logical relationship between two tasks
    and optional lag time between them.
    '''
    
    __tablename__ = 'task_dependencies'
    
    predecessor_id: Mapped[str] = mapped_column(
        ForeignKey('tasks.id', ondelete='CASCADE'),
        nullable=False
    )
    
    successor_id: Mapped[str] = mapped_column(
        ForeignKey('tasks.id', ondelete='CASCADE'),
        nullable=False
    )
    
    dependency_type: Mapped[str] = mapped_column(
        String(3),
        default=DependencyType.FS.value,
        nullable=False
    )
    
    lag: Mapped[float] = mapped_column(Float, default=0.0)  # In days
    
    # Relationships
    predecessor: Mapped['Task'] = relationship(
        'Task',
        foreign_keys=[predecessor_id],
        back_populates='successors'
    )
    
    successor: Mapped['Task'] = relationship(
        'Task',
        foreign_keys=[successor_id],
        back_populates='predecessors'
    )
    
    def __repr__(self) -> str:
        return f'<TaskDependency({self.predecessor_id} -> {self.successor_id}, type={self.dependency_type})>'

