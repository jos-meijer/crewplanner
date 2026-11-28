import pytest
from httpx import AsyncClient


@pytest.mark.anyio
@pytest.mark.parametrize("pad", ["/", "/vrijwilligers/nieuw", "/vrijwilligers/1", "/teamleider"])
async def test_pagina_laadt(client: AsyncClient, pad: str):
    response = await client.get(pad)

    assert response.status_code == 200
    assert "Crewplanner" in response.text


@pytest.mark.anyio
async def test_onbekende_pagina_toont_foutpagina(client: AsyncClient):
    response = await client.get("/bestaat-niet")

    assert response.status_code == 404
    assert "Fout 404" in response.text


@pytest.mark.anyio
async def test_health(client: AsyncClient):
    response = await client.get("/health")

    assert response.json() == {"status": "ok"}
