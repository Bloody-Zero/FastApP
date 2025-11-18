from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from . import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    full_name = Column(String(255))
    last_login = Column(DateTime, nullable=True)

    # Relationships
    tasks = relationship("Task", back_populates="user")
    projects = relationship("Project", back_populates="user")
    comments = relationship("Comment", back_populates="user")
    categories = relationship("Category", back_populates="user")
    notes = relationship("Note", back_populates="user")
    files = relationship("File", back_populates="user")