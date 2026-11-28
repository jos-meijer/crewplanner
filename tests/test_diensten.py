import pytest
from httpx import AsyncClient

from tests.conftest import voeg_vrijwilliger_toe


@pytest.mark.anyio
async def test_alle_diensten_ophalen(client: AsyncClient):
    response = await client.get("/api/diensten")

    assert response.status_code == 200
    ids = [dienst["id"] for dienst in response.json()]
    assert "bar-vrijdagavond" in ids


@pytest.mark.anyio
async def test_indeling_van_de_bardienst(client: AsyncClient):
    await voeg_vrijwilliger_toe(client, naam="Sanne", leeftijd=22)
    await voeg_vrijwilliger_toe(client, naam="Milan", leeftijd=17)

    response = await client.get("/api/diensten/bar-vrijdagavond/indeling")

    uitkomsten = {regel["vrijwilliger"]["naam"]: regel["uitkomst"] for regel in response.json()}
    assert uitkomsten == {"Sanne": "Kan ingedeeld worden", "Milan": "Kan niet"}


@pytest.mark.anyio
async def test_onbekende_dienst_geeft_404(client: AsyncClient):
    response = await client.get("/api/diensten/bestaat-niet/indeling")

    assert response.status_code == 404
    assert response.json()["detail"] == "Dienst niet gevonden"
