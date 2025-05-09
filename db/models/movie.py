# db/models/movie.py

from sqlalchemy import Column, Integer, CheckConstraint
from sqlalchemy.orm import relationship
from ..session import Base


class Movie(Base):
    __tablename__: str = "movies"

    __table_args__: tuple[CheckConstraint] = (
        CheckConstraint(sqltext="code > 0", name="check_code_gt_0"),
        CheckConstraint(sqltext="message_id > 0", name="check_message_id_gt_0")
    )

    code = Column(Integer, primary_key=True)
    message_id = Column(Integer, unique=True, nullable=False)

    translations = relationship(argument="MovieTranslation", back_populates="movie")
