# db/models/movie.py

from sqlalchemy import Column, Integer, CheckConstraint
from sqlalchemy.orm import relationship
from ..session import Base


class Movie(Base):
    __tablename__ = "movies"

    __table_args__ = CheckConstraint(sqltext="code > 0", name="check_code_gt_0"),

    code = Column(Integer, primary_key=True)

    translations = relationship("MovieTranslation", back_populates="movie")
