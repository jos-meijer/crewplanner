from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

import models
from database import DbSession
from regels.diensten import DIENSTEN, dienst_met_id
from regels.indeling import indeling
from schemas import DienstResponse, Indeling

router = APIRouter()


@router.get("", response_model=list[DienstResponse])
async def diensten_ophalen():
    return DIENSTEN


@router.get("/{dienst_id}/indeling", response_model=list[Indeling])
async def indeling_ophalen(dienst_id: str, db: DbSession):
    dienst = dienst_met_id(dienst_id)
    if not dienst:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dienst niet gevonden")
    result = await db.execute(select(models.Vrijwilliger).order_by(models.Vrijwilliger.naam))
    return indeling(dienst, result.scalars().all())
