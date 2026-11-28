# AGENTS.md

## Project

Crewplanner, een prototype in FastAPI met async SQLAlchemy, Pydantic, Alembic en SQLite. De pagina's zijn Jinja-templates met Bootstrap, net als in de FastAPI Full Course van Corey Schafer. Nieuwe gegevens gaan via JavaScript naar de API. Waar het over gaat staat in `README.md`, het plan en de stand van zaken in `plan.md`. Alle data is nepdata.

## Opbouw

Elke map heeft een eigen `AGENTS.md` met de afspraken die alleen daar gelden.

- `main.py`: de app, de HTML-pagina's en de foutpagina's. De pagina's halen hun data op met de functies uit `routers/`, net als de API
- `config.py`: instellingen uit `.env`
- `database.py`: de verbinding met de database
- `models.py`: de tabellen
- `schemas.py`: wat de API in- en uitgaat, met de controles op invoer en de foutmeldingen in het Nederlands
- `populate_db.py`: vult de database met nepdata
- `routers/`: de API onder `/api`
- `regels/`: de diensten en de regels voor het indelen
- `templates/` en `static/`: de pagina's en het JavaScript
- `alembic/`: de migraties van de database
- `tests/`: de tests

## Stijl

- Schrijf nieuwe code in dezelfde stijl als de bestaande code.
- Gebruik Nederlandse namen, zoals vrijwilliger en dienst.
- Gebruik `async` en `await` voor alles wat met de database praat.
- Voeg geen bibliotheken toe zonder het eerst te vragen.
- Schrijf geen comments die herhalen wat de code al zegt.

## Starten en testen

- Installeren: `uv sync`, en de eerste keer `cp .env.example .env`
- Database aanmaken of bijwerken: `uv run alembic upgrade head`
- Nepdata laden: `uv run python populate_db.py`
- App starten: `uv run fastapi dev main.py`, daarna http://127.0.0.1:8000 en http://127.0.0.1:8000/docs
- Testen: `uv run pytest -v`. Draai de tests na elke wijziging.

## Git

- Commit alleen als ik erom vraag.
- Push nooit naar main.
