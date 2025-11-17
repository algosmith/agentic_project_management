'''
Resource and ResourceAssignment models for project resources.
Manages labor, equipment, and material resources and their assignments to tasks.
'''

from decimal import Decimal
from enum import Enum
from typing import List, Optional

from sqlalchemy import Float, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, UUIDMixin


class ResourceType(str, Enum):
    '''Types of resources in the system.'''
    LABOR = 'labor'
    EQUIPMENT = 'equipment'
    MATERIAL = 'material'


class Resource(Base, UUIDMixin, TimestampMixin):
    '''
    Resource entity representing people, equipment, or materials.
    
    Resources can be assigned to tasks with specific units/quantities
    and have associated costs.
    '''
    
    __tablename__ = 'resources'
    
    # Basic Information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Type
    resource_type: Mapped[str] = mapped_column(
        String(20),
        default=ResourceType.LABOR.value,
        nullable=False
    )
    
    # Availability
    max_units: Mapped[float] = mapped_column(Float, default=1.0)  # Max availability (e.g., 1.0 = 100%)
    
    # Cost
    cost_per_unit: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    
    # Calendar
    calendar_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey('calendars.id', ondelete='SET NULL'),
        nullable=True
    )
    
    # Organizational
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    department: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Relationships
    calendar: Mapped[Optional['Calendar']] = relationship('Calendar')
    
    assignments: Mapped[List['ResourceAssignment']] = relationship(
        'ResourceAssignment',
        back_populates='resource',
        cascade='all, delete-orphan'
    )
    
    def __repr__(self) -> str:
        return f'<Resource(id={self.id}, code={self.code}, name={self.name}, type={self.resource_type})>'


class ResourceAssignment(Base, UUIDMixin, TimestampMixin):
    '''
    Assignment of a resource to a task.
    
    Tracks the units/quantity assigned, budgeted cost,
    and actual cost for the assignment.
    '''
    
    __tablename__ = 'resource_assignments'
    
    task_id: Mapped[str] = mapped_column(
        ForeignKey('tasks.id', ondelete='CASCADE'),
        nullable=False
    )
    
    resource_id: Mapped[str] = mapped_column(
        ForeignKey('resources.id', ondelete='CASCADE'),
        nullable=False
    )
    
    # Units assigned (e.g., 0.5 = 50% allocation for labor)
    units: Mapped[float] = mapped_column(Float, default=1.0)
    
    # Cost tracking
    budgeted_cost: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    actual_cost: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal('0'))
    
    # Notes
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relationships
    task: Mapped['Task'] = relationship('Task', back_populates='resource_assignments')
    resource: Mapped['Resource'] = relationship('Resource', back_populates='assignments')
    
    def __repr__(self) -> str:
        return f'<ResourceAssignment(task={self.task_id}, resource={self.resource_id}, units={self.units})>'

