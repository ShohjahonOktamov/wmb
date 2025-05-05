# db/models/movie.py

from sqlalchemy import Column, Integer, BigInteger, String

from ..db_session import Base


class Movie(Base):
    __tablename__: str = "movies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(BigInteger, unique=True, index=True, nullable=False)
    title = Column(String, index=True, nullable=False)
    message_id = Column(BigInteger, index=True, unique=True, nullable=False)
