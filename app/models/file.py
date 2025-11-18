from sqlalchemy import Column, String, Text, Integer, ForeignKey, BigInteger
from sqlalchemy.orm import relationship
from . import BaseModel


class File(BaseModel):
    __tablename__ = "files"

    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(BigInteger)  # in bytes
    mime_type = Column(String(100))
    description = Column(Text)
    user_id = Column(Integer, ForeignKey("users.id"))
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=True)

    user = relationship("User", back_populates="files")
    task = relationship("Task", back_populates="files")