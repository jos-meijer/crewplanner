from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Vrijwilliger(Base):
    __tablename__ = "vrijwilligers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    naam: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), nullable=False)
    team: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    leeftijd: Mapped[int | None] = mapped_column(Integer, nullable=True)
    heeft_ehbo: Mapped[bool] = mapped_column(Boolean, default=False, server_default="0")
