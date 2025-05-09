# db/models/user.py

from sqlalchemy import Column, Integer, BigInteger, Enum, CheckConstraint

from ..session import Base
from ..enums import LanguageEnum


class User(Base):
    __tablename__: str = "users"

    __table_args__: tuple[CheckConstraint] = (
        CheckConstraint(sqltext="telegram_id > 0", name="check_telegram_id_gt_0"),
        CheckConstraint(sqltext="char_length(language) <= 2", name="check_language_length_lte_2")
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(BigInteger, unique=True, index=True, nullable=False)
    language = Column(Enum(LanguageEnum, name="language_enum", native_enum=False))
