from sqlalchemy import Boolean, ForeignKey, Integer, String, event
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

STANDAARDTEAMS = ["bar", "kassa", "opbouw", "informatie"]


class Team(Base):
    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    naam: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)


@event.listens_for(Team.__table__, "after_create")
def standaardteams_toevoegen(tabel, verbinding, **_):
    verbinding.execute(tabel.insert(), [{"naam": naam} for naam in STANDAARDTEAMS])


class Vrijwilliger(Base):
    __tablename__ = "vrijwilligers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    naam: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), nullable=False)
    team: Mapped[str] = mapped_column(String(20), ForeignKey("teams.naam"), nullable=False, index=True)
    leeftijd: Mapped[int | None] = mapped_column(Integer, nullable=True)
    heeft_ehbo: Mapped[bool] = mapped_column(Boolean, default=False, server_default="0")
