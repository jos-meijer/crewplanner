import pytest
from httpx import AsyncClient

from tests.conftest import voeg_vrijwilliger_toe


@pytest.mark.anyio
async def test_de_standaardteams_staan_klaar(client: AsyncClient):
    response = await client.get("/api/teams")

    assert response.status_code == 200
    assert [team["naam"] for team in response.json()] == ["bar", "kassa", "opbouw", "informatie"]


@pytest.mark.anyio
async def test_team_toevoegen_en_ophalen(client: AsyncClient):
    response = await client.post("/api/teams", json={"naam": "  Catering "})

    assert response.status_code == 201
    assert response.json()["naam"] == "catering"
    assert (await client.get("/api/teams/catering")).status_code == 200


@pytest.mark.anyio
async def test_een_team_dat_al_bestaat_wordt_geweigerd(client: AsyncClient):
    response = await client.post("/api/teams", json={"naam": "Bar"})

    assert response.status_code == 409
    fout = response.json()["detail"][0]
    assert fout["loc"][-1] == "naam"
    assert fout["msg"] == "Er is al een team met deze naam."


@pytest.mark.anyio
async def test_teamnaam_met_een_schuine_streep_wordt_geweigerd(client: AsyncClient):
    response = await client.post("/api/teams", json={"naam": "bar/kassa"})

    assert response.status_code == 422
    assert response.json()["detail"][0]["msg"] == "Gebruik alleen letters, cijfers, spaties en streepjes."


@pytest.mark.anyio
async def test_onbekend_team_geeft_404(client: AsyncClient):
    response = await client.get("/api/teams/catering")

    assert response.status_code == 404
    assert response.json()["detail"] == "Team niet gevonden"


@pytest.mark.anyio
async def test_team_hernoemen_neemt_de_vrijwilligers_mee(client: AsyncClient):
    nieuw = await voeg_vrijwilliger_toe(client, team="bar")

    response = await client.put("/api/teams/bar", json={"naam": "tap"})

    assert response.status_code == 200
    assert response.json()["naam"] == "tap"
    assert (await client.get(f"/api/vrijwilligers/{nieuw['id']}")).json()["team"] == "tap"
    assert (await client.get("/api/teams/bar")).status_code == 404


@pytest.mark.anyio
async def test_hernoemen_naar_een_bestaand_team_wordt_geweigerd(client: AsyncClient):
    response = await client.put("/api/teams/bar", json={"naam": "kassa"})

    assert response.status_code == 409


@pytest.mark.anyio
async def test_leeg_team_verwijderen(client: AsyncClient):
    await client.post("/api/teams", json={"naam": "catering"})

    response = await client.delete("/api/teams/catering")

    assert response.status_code == 204
    assert (await client.get("/api/teams/catering")).status_code == 404


@pytest.mark.anyio
async def test_team_met_vrijwilligers_kan_niet_weg(client: AsyncClient):
    await voeg_vrijwilliger_toe(client, team="kassa")

    response = await client.delete("/api/teams/kassa")

    assert response.status_code == 409
    assert response.json()["detail"] == "Team kassa heeft nog 1 vrijwilliger. Verplaats of verwijder die eerst."


@pytest.mark.anyio
async def test_vrijwilliger_toevoegen_aan_een_nieuw_team(client: AsyncClient):
    await client.post("/api/teams", json={"naam": "catering"})

    nieuw = await voeg_vrijwilliger_toe(client, team="catering")

    assert nieuw["team"] == "catering"


@pytest.mark.anyio
async def test_teampagina_van_een_nieuw_team(client: AsyncClient):
    await client.post("/api/teams", json={"naam": "catering"})

    response = await client.get("/teams/catering")

    assert response.status_code == 200
    assert "Team Catering" in response.text


@pytest.mark.anyio
async def test_teampagina_van_een_onbekend_team_geeft_404(client: AsyncClient):
    response = await client.get("/teams/catering")

    assert response.status_code == 404
    assert "Team niet gevonden" in response.text
