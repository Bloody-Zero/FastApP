from sqlalchemy import Column, String, Text, Integer, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from . import BaseModel


class Task(BaseModel):
    __tablename__ = "tasks"

    title = Column(String(255), nullable=False)
    description = Column(Text)
    status = Column(Enum('pending', 'in_progress', 'completed'), default='pending')
    priority = Column(Enum('low', 'medium', 'high'), default='medium')
    due_date = Column(DateTime)
    user_id = Column(Integer, ForeignKey("users.id"))
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)

    user = relationship("User", back_populates="tasks")
    project = relationship("Project", back_populates="tasks")
    comments = relationship("Comment", back_populates="task")
    categories = relationship("Category", secondary="task_categories", back_populates="tasks")
    files = relationship("File", back_populates="task")