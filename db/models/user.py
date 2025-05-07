# db/models/user.py

from sqlalchemy import Column, Integer, BigInteger, Enum

from ..session import Base
from ..enums import LanguageEnum


class User(Base):
    __tablename__: str = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(BigInteger, unique=True, index=True, nullable=False)
    language = Column(Enum(LanguageEnum, name="language_enum", native_enum=False))
