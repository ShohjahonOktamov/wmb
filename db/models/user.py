# db/models/user.py

from sqlalchemy import Column, Integer, BigInteger

from ..db_session import Base


class User(Base):
    __tablename__: str = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(BigInteger, unique=True, index=True, nullable=False)
