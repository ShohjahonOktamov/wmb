# db/init_db.py

import logging

from sqlalchemy.exc import SQLAlchemyError

from db import engine, Base
from db.models import Movie, MovieTranslation, User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def init_db() -> None:
    try:
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

        logger.info("Database tables created successfully.")

    except SQLAlchemyError as e:
        logger.error(f"Error creating tables: {e}")
        raise


if __name__ == "__main__":
    import asyncio

    asyncio.run(init_db())
