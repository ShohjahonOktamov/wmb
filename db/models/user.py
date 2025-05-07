# db/models/user.py

from sqlalchemy import Column, Integer, BigInteger

from ..session import Base


class User(Base):
    __tablename__: str = "users"

    id = Column(Integer, autoincrement=True, primary_key=True)
    telegram_id = Column(BigInteger, index=True, unique=True, nullable=False)
