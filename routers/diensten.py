from fastapi import APIRouter, HTTPException, status

from database import DbSession
from regels.diensten import DIENSTEN, Dienst, dienst_met_id
from regels.indeling import indeling
from routers.vrijwilligers import alle_vrijwilligers
from schemas import DienstResponse, Indeling

router = APIRouter()


def dienst_of_404(dienst_id: str) -> Dienst:
    dienst = dienst_met_id(dienst_id)
    if not dienst:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dienst niet gevonden")
    return dienst


@router.get("", response_model=list[DienstResponse])
async def diensten_ophalen():
    return DIENSTEN


@router.get("/{dienst_id}/indeling", response_model=list[Indeling])
async def indeling_ophalen(dienst_id: str, db: DbSession):
    dienst = dienst_of_404(dienst_id)
    return indeling(dienst, await alle_vrijwilligers(db))
