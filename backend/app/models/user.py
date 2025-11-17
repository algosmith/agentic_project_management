'''
User model for authentication and authorization.
Manages user accounts, roles, and permissions.
'''

from enum import Enum
from typing import List, Optional

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, UUIDMixin


class UserRole(str, Enum):
    '''User roles for role-based access control.'''
    ADMIN = 'admin'
    PROJECT_MANAGER = 'project_manager'
    TEAM_MEMBER = 'team_member'
    VIEWER = 'viewer'


class User(Base, UUIDMixin, TimestampMixin):
    '''
    User entity for authentication and authorization.
    
    Stores user credentials, profile information, and role.
    '''
    
    __tablename__ = 'users'
    
    # Authentication
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Profile
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # Authorization
    role: Mapped[str] = mapped_column(
        String(50),
        default=UserRole.TEAM_MEMBER.value,
        nullable=False
    )
    
    # Relationships
    projects: Mapped[List['Project']] = relationship(
        'Project',
        back_populates='owner'
    )
    
    conversations: Mapped[List['Conversation']] = relationship(
        'Conversation',
        back_populates='user',
        cascade='all, delete-orphan'
    )
    
    @property
    def full_name(self) -> str:
        '''Returns the user's full name.'''
        return f'{self.first_name} {self.last_name}'
    
    def __repr__(self) -> str:
        return f'<User(id={self.id}, email={self.email}, role={self.role})>'

