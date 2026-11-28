# Alembic

- Hier staan de migraties: elke wijziging aan een tabel is een nieuw bestand in `versions/`.
- Tabel veranderd in `models.py`? Maak een migratie met `uv run alembic revision --autogenerate -m "korte omschrijving"` en draai daarna `uv run alembic upgrade head`.
- Lees een nieuwe migratie na voordat je hem draait.
- Pas een bestaande migratie nooit aan, en wis de database niet om een wijziging erdoor te krijgen.
