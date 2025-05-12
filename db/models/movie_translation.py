# db/models/movie_translation.py

from sqlalchemy import Column, Integer, String, ForeignKey, Enum, CheckConstraint, PrimaryKeyConstraint
from sqlalchemy.orm import relationship

from ..enums import LanguageEnum

from ..session import Base


class MovieTranslation(Base):
    __tablename__ = "movie_translations"

    __table_args__ = (
        CheckConstraint(sqltext="message_id > 0", name="check_message_id_gt_0"),
        PrimaryKeyConstraint("code", "language", name="movie_language_pk")
    )

    code = Column(Integer, ForeignKey("movies.code"), nullable=False)
    title = Column(String, nullable=False)
    language = Column(Enum(LanguageEnum, name="language_enum", native_enum=False), nullable=False)
    message_id = Column(Integer, unique=True, nullable=False)

    movie = relationship("Movie", back_populates="translations")
