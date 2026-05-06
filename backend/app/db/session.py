from sqlalchemy.engine import create_engine
from sqlalchemy.orm  import sessionmaker
from app.core.config import Settings

settings = Settings()

engine = create_engine(settings.DATABASE_URL)

Sessionlocal = sessionmaker(
    bind = engine,
    autoflush = False,
    autocommit = False
)