import uuid
# For each and every tables we need the primary key
# uuid generates the unique number
# For the primary key we use uuid which is a unique number
from datetime import datetime

from sqlalchemy import DateTime, String, func
# sqlalchemy provides a utility called func. This func has the function called "now".
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

# We are just defining the user model. Alembic will craete the DB table using this class.
class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(100))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # We have the shape of tables now.
    # Now we have to run migrations with the help of alembic.

