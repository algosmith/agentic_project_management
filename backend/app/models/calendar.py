'''
Calendar model for defining working days and hours.
Used to calculate actual working time for tasks and resources.
'''

from typing import Dict, List, Optional

from sqlalchemy import JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDMixin


class Calendar(Base, UUIDMixin, TimestampMixin):
    '''
    Calendar entity defining working days, hours, and holidays.
    
    Used for accurate schedule calculation considering non-working time.
    Can be assigned to projects, tasks, or resources.
    '''
    
    __tablename__ = 'calendars'
    
    # Basic Information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Working Hours per Day
    # Format: {"monday": [{"start": "09:00", "end": "17:00"}], ...}
    working_hours: Mapped[Optional[Dict]] = mapped_column(JSON, nullable=True)
    
    # Holidays
    # Format: [{"date": "2026-01-01", "name": "New Year"}, ...]
    holidays: Mapped[Optional[List]] = mapped_column(JSON, nullable=True)
    
    # Exceptions (specific date overrides)
    # Format: [{"date": "2026-03-15", "working_hours": [...]}]
    exceptions: Mapped[Optional[List]] = mapped_column(JSON, nullable=True)
    
    # Default hours per day (for simple calculations)
    hours_per_day: Mapped[float] = mapped_column(default=8.0)
    
    # Default hours per week
    hours_per_week: Mapped[float] = mapped_column(default=40.0)
    
    def __repr__(self) -> str:
        return f'<Calendar(id={self.id}, name={self.name})>'

