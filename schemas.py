from typing import Literal, get_args

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Team = Literal["bar", "kassa", "opbouw", "informatie"]
TEAMS = list(get_args(Team))


class VrijwilligerBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    naam: str = Field(min_length=1, max_length=100)
    email: EmailStr = Field(max_length=120)
    team: Team
    leeftijd: int | None = Field(default=None, ge=0)
    heeft_ehbo: bool = False


class VrijwilligerCreate(VrijwilligerBase):
    pass


class VrijwilligerResponse(VrijwilligerBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class DienstResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    naam: str
    wanneer: str
    minimale_leeftijd: int
    ehbo_nodig: bool
    status: str


class DienstBeoordeling(BaseModel):
    dienst: str
    uitkomst: str
    reden: str


class Indeling(BaseModel):
    vrijwilliger: VrijwilligerResponse
    uitkomst: str
    reden: str
