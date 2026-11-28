# Templates

Elke pagina begint met `{% extends "layout.html" %}` en gebruikt Bootstrap 5, met de stijl van `content-section` en `article-title`.

- De titel van een pagina staat in `{% block kop %}`, boven de kolommen. Een kaart met een kop en een lijst bouw je zoals de dagen op `home.html`, met `kaart-kop` en een `list-group-flush`.
- Een pagina toont de data die `main.py` meegeeft. Nieuwe gegevens gaan via JavaScript naar de API, met een modal zoals bij Nieuwe vrijwilliger.
- Gebruik voor een uitkomst de kleuren uit `KLEUR`, dus groen, oranje of rood.
- Schrijf alle teksten in het Nederlands, in gewone taal voor een vrijwilliger.
