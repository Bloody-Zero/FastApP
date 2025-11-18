from sqlalchemy import Column, String, Text, Integer, ForeignKey
from sqlalchemy.orm import relationship
from . import BaseModel


class Category(BaseModel):
    __tablename__ = "categories"

    name = Column(String(100), nullable=False)
    description = Column(Text)
    color = Column(String(7))  # HEX color
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", back_populates="categories")
    tasks = relationship("Task", secondary="task_categories", back_populates="categories")


class TaskCategory(BaseModel):
    __tablename__ = "task_categories"

    task_id = Column(Integer, ForeignKey("tasks.id"), primary_key=True)
    category_id = Column(Integer, ForeignKey("categories.id"), primary_key=True)