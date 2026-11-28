from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

import models
from database import DbSession
from regels.diensten import DIENSTEN
from regels.indeling import beoordeel
from schemas import DienstBeoordeling, Team, VrijwilligerCreate, VrijwilligerResponse

router = APIRouter()


async def vrijwilliger_of_404(db: DbSession, vrijwilliger_id: int) -> models.Vrijwilliger:
    vrijwilliger = await db.get(models.Vrijwilliger, vrijwilliger_id)
    if not vrijwilliger:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vrijwilliger niet gevonden")
    return vrijwilliger


async def alle_vrijwilligers(db: DbSession, team: str | None = None) -> list[models.Vrijwilliger]:
    query = select(models.Vrijwilliger).order_by(models.Vrijwilliger.naam)
    if team:
        query = query.where(models.Vrijwilliger.team == team)
    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("", response_model=list[VrijwilligerResponse])
async def vrijwilligers_ophalen(db: DbSession, team: Team | None = None):
    return await alle_vrijwilligers(db, team)


@router.post("", response_model=VrijwilligerResponse, status_code=status.HTTP_201_CREATED)
async def vrijwilliger_toevoegen(vrijwilliger: VrijwilligerCreate, db: DbSession):
    nieuwe_vrijwilliger = models.Vrijwilliger(**vrijwilliger.model_dump())
    db.add(nieuwe_vrijwilliger)
    await db.commit()
    await db.refresh(nieuwe_vrijwilliger)
    return nieuwe_vrijwilliger


@router.get("/{vrijwilliger_id}", response_model=VrijwilligerResponse)
async def vrijwilliger_ophalen(vrijwilliger_id: int, db: DbSession):
    return await vrijwilliger_of_404(db, vrijwilliger_id)


@router.get("/{vrijwilliger_id}/diensten", response_model=list[DienstBeoordeling])
async def diensten_beoordelen(vrijwilliger_id: int, db: DbSession):
    vrijwilliger = await vrijwilliger_of_404(db, vrijwilliger_id)
    beoordelingen = []
    for dienst in DIENSTEN:
        uitkomst, reden = beoordeel(vrijwilliger, dienst)
        beoordelingen.append(DienstBeoordeling(dienst=dienst.naam, uitkomst=uitkomst, reden=reden))
    return beoordelingen
