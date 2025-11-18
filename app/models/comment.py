from sqlalchemy import Column, Text, Integer, ForeignKey
from sqlalchemy.orm import relationship
from . import BaseModel


class Comment(BaseModel):
    __tablename__ = "comments"

    content = Column(Text, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    task_id = Column(Integer, ForeignKey("tasks.id"))

    user = relationship("User", back_populates="comments")
    task = relationship("Task", back_populates="comments")