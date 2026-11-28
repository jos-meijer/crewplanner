# Tests

- Geef een test een Nederlandse naam die zegt wat er gecontroleerd wordt, zoals `test_zeventienjarige_kan_geen_bardienst_draaien`.
- Tests voor de API gebruiken de fixture `client` uit `conftest.py`, met een eigen testdatabase. Ze raken de echte database nooit.
- Pas een bestaande test nooit aan om hem groen te krijgen. Vraag het eerst.
- Draai de tests met `uv run pytest -v`.
