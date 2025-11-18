from sqlalchemy import Column, String, Text, Integer, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from . import BaseModel


class Note(BaseModel):
    __tablename__ = "notes"

    title = Column(String(255), nullable=False)
    content = Column(Text)
    is_pinned = Column(Boolean, default=False)
    color = Column(String(7))  # HEX color for UI
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", back_populates="notes")