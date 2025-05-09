# db/models/movie_translation.py

from sqlalchemy import Column, Integer, ForeignKey, Enum, CheckConstraint, PrimaryKeyConstraint
from sqlalchemy.orm import relationship

from ..enums import LanguageEnum

from ..session import Base


class MovieTranslation(Base):
    __tablename__: str = "movie_translations"

    __table_args__: tuple[CheckConstraint] = (
        CheckConstraint(sqltext="message_id > 0", name="check_message_id_gt_0"),
        PrimaryKeyConstraint("code", "language", name="movie_language_pk")  # Composite primary key
    )

    code = Column(Integer, ForeignKey(column="movies.code"), nullable=False)
    language = Column(Enum(LanguageEnum, name="language_enum", native_enum=False), nullable=False)
    message_id = Column(Integer, unique=True, nullable=False)

    movie = relationship(argument="Movie", back_populates="translations")
