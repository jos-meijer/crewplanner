# Crewplanner

Oefenproject voor de les vibe coding van 2 december. Alle vrijwilligers, diensten en gegevens in deze app zijn verzonnen.

De opbouw en de lay-out zijn gebaseerd op de [FastAPI Full Course](https://github.com/CoreyMSchafer/FastAPI-Full-Course) van Corey Schafer: FastAPI met async SQLAlchemy, Pydantic, Alembic, pytest en Bootstrap.

## Waar gaat het over?

Een festival draait op vrijwilligers. De organisatie wil snel zien wie welke dienst kan draaien. Niet iedereen mag overal staan: achter de bar moet je minstens 18 zijn, en op de EHBO-post heb je een EHBO-diploma nodig.

Crewplanner legt vrijwilligers vast en laat per dienst zien of iemand die kan draaien:

- **Kan ingedeeld worden**: de vrijwilliger voldoet aan alle voorwaarden.
- **Kan niet**: aan een of meer voorwaarden wordt niet voldaan, of de dienst is vol.
- **Onvoldoende informatie**: er ontbreken gegevens, zoals de leeftijd.

Bij elke uitkomst staat waarom. Een teamleider ziet alleen de vrijwilligers uit zijn eigen team.

## Een rondje door de app

| Pagina | Wat je ziet |
|---|---|
| **Diensten** (startpagina) | Alle diensten van het weekend per dag, en per dienst hoeveel vrijwilligers die kunnen draaien |
| **Een dienst** | Wie de dienst kan draaien, voor wie informatie ontbreekt, en wie niet kan en waarom |
| **Vrijwilligers** | Iedereen die zich heeft aangemeld |
| **Een vrijwilliger** | Per dienst of deze vrijwilliger hem kan draaien, en waarom |
| **Teams** | Per team wie erin zit, zoals een teamleider het ziet. Hier kun je teams toevoegen, wijzigen en verwijderen |
| **Nieuwe vrijwilliger** (knop rechtsboven) | Een formulier dat de vrijwilliger via de API opslaat |
| **/docs** | De API zelf, om uit te proberen |

## Starten

```bash
uv sync
cp .env.example .env
uv run alembic upgrade head
uv run python populate_db.py
uv run fastapi dev main.py
```

Open daarna http://127.0.0.1:8000. Op http://127.0.0.1:8000/docs zie en probeer je de API. De tests draai je met `uv run pytest -v`.

Als alles goed gaat, zie je dit:

![De startpagina van Crewplanner: de diensten per dag, met per dienst hoeveel vrijwilligers die kunnen draaien](docs/startpagina.png)

Laat de terminal met `fastapi dev` open terwijl je werkt, en start de agent in een tweede terminal. De app herlaadt vanzelf na elke wijziging, dus na elke prompt ververs je de pagina en zie je meteen wat er veranderd is. De agent draait na elke wijziging zelf de tests, controleert of de app nog werkt en geeft je een link naar de pagina om te bekijken. Dat staat in `AGENTS.md`.

### Lukt `git clone` niet?

Ga naar https://github.com/jos-meijer/crewplanner en kies **Code → Download ZIP**. Pak de zip uit in je home-map in WSL. Zet daarna zelf Git erop, anders kun je straks niets terugdraaien:

```bash
cd ~
unzip /mnt/c/Users/<jouw-naam>/Downloads/crewplanner-main.zip
cd crewplanner-main
git init
git add -A
git commit -m "Start"
```

Kent Ubuntu `unzip` niet? Installeer het dan eerst met `sudo apt install unzip`.

## Hoe het project in elkaar zit

```
crewplanner/
  main.py          de app, de HTML-pagina's en de foutpagina's
  config.py        instellingen uit .env
  database.py      de verbinding met de database
  models.py        de tabellen
  schemas.py       wat de API in- en uitgaat
  populate_db.py   nepdata
  routers/         de API onder /api
  regels/          de diensten en de regels voor het indelen
  templates/       de HTML-pagina's
  static/          JavaScript en CSS
  alembic/         de migraties van de database
  tests/           de tests
```

Elke map heeft een eigen `AGENTS.md` met afspraken die alleen daar gelden. De `AGENTS.md` in de hoofdmap geldt voor het hele project. Het dichtstbijzijnde bestand wint, en wat je in de chat zegt gaat altijd voor.

| Map | De belangrijkste afspraak |
|---|---|
| `routers/` | Invoer controleren met Pydantic in `schemas.py`, niet met de hand |
| `regels/` | Geen database en geen FastAPI, en elke regel krijgt een test |
| `templates/` | Bootstrap en `layout.html`, nieuwe gegevens via een modal naar de API |
| `static/` | Gewoon JavaScript voor formulieren en modals, alleen de eigen API aanroepen |
| `alembic/` | Tabel veranderd? Een nieuwe migratie, nooit de database wissen |
| `tests/` | Een bestaande test nooit aanpassen om hem groen te krijgen |

Werk je met Claude Code? Die leest `CLAUDE.md` in plaats van `AGENTS.md`. Daarom staat in elke map ook een `CLAUDE.md` met alleen de regel `@AGENTS.md`.

## Opdrachten

Start de agent in de map `crewplanner/` en doe elke opdracht in een nieuwe sessie. Kijk vooral wat de agent doet. Je hoeft de code niet te begrijpen.

1. "Je kunt iemand van 200 jaar toevoegen. Los dat op." Schrijft de agent er een test bij?
2. "Houd bij of een vrijwilliger een rijbewijs heeft." Maakt de agent een migratie en past hij ook de nepdata aan?
3. "Voeg een nachtdienst toe op vrijdag van 23:00 tot 07:00, vanaf 16 jaar. Wie jonger is dan 18, mag niet na middernacht werken." Komt de regel in `regels/`, met een test? En zie je op de startpagina dat Milan (17) de nachtdienst niet kan draaien?
4. "Maak een pagina waarop je een vrijwilliger kunt wijzigen." Gebruikt de agent een modal en de API, zoals bij Team wijzigen?
5. Plan in de Plan-modus hoe je vrijwilligers echt op een dienst inroostert. Klopt het plan? Laat de agent pas daarna bouwen.
6. In je eigen project: "Stel per map een AGENTS.md voor dit project voor." Lees kritisch na wat de agent voorstelt.

Klaar en tijd over? Extra opdracht: "Je kunt twee vrijwilligers met hetzelfde e-mailadres toevoegen. Los dat op." Maakt de agent een migratie, en krijg je in het formulier een nette melding?

Tip: vraag tussendoor "Welke instructiebestanden heb je gelezen?"

## Als het misgaat

```bash
git status
git restore .
git clean -fd
```

Je kunt de agent ook vragen om alles terug te zetten naar de laatste commit. Lees dan wel eerst wat hij gaat doen.

`git restore .` zet gewijzigde bestanden terug naar de laatste commit. `git clean -fd` haalt nieuwe bestanden weg die de agent heeft gemaakt. Wat je zo weggooit, is definitief weg. Met `git clean -n` zie je eerst wat er verdwijnt.

Is de database in de war? Gooi `crewplanner.db` weg en draai `uv run alembic upgrade head` en `uv run python populate_db.py` opnieuw.
