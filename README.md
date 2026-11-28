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

## Installeren

Je hebt Git en uv nodig. uv regelt ook Python, dat hoef je niet apart te installeren. OpenCode heb je al uit les 1.

### Windows

Werk in Ubuntu (WSL), net als in les 1. Open **Ubuntu** via het Startmenu en volg de stappen bij [Linux en WSL](#linux-en-wsl). Zet het project in je Ubuntu-thuismap (`cd ~`), niet ergens onder `/mnt/c/`: daar is alles veel trager, en ziet de app wijzigingen soms niet.

Werk je zonder WSL, met de desktop-app van OpenCode? Open dan **PowerShell** en typ:

```powershell
winget install --id Git.Git -e
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Sluit PowerShell en open een nieuwe. Ga daarna verder bij [Het project ophalen en starten](#het-project-ophalen-en-starten). De commando's daar werken ook in PowerShell.

### macOS

Open **Terminal** (Cmd + spatie, typ "Terminal") en typ:

```bash
xcode-select --install
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Het eerste commando installeert Git. Krijg je een venster, kies dan **Installeren** en wacht tot het klaar is. Zegt het dat het al geïnstalleerd is, dan is dat ook goed. Sluit daarna de Terminal en open een nieuwe.

### Linux en WSL

```bash
sudo apt update
sudo apt install -y git curl unzip
curl -LsSf https://astral.sh/uv/install.sh | sh
exec $SHELL
```

Gebruik je geen Ubuntu of Debian, installeer Git dan met de pakketbeheerder van je distributie.

### Klopt het?

```bash
git --version
uv --version
```

Zie je bij allebei een versienummer, dan ben je klaar. Heb je Git nog nooit gebruikt, vertel Git dan wie je bent. Anders kun je straks niet committen:

```bash
git config --global user.name "Jouw Naam"
git config --global user.email "jij@voorbeeld.nl"
```

### Het project ophalen en starten

```bash
git clone https://github.com/jos-meijer/crewplanner.git
cd crewplanner
uv sync
cp .env.example .env
uv run alembic upgrade head
uv run python populate_db.py
uv run fastapi dev main.py
```

Open daarna http://127.0.0.1:8000. Op http://127.0.0.1:8000/docs zie en probeer je de API. Als alles goed gaat, zie je dit:

![De startpagina van Crewplanner: de diensten per dag, met per dienst hoeveel vrijwilligers die kunnen draaien](docs/startpagina.png)

Laat de terminal met `fastapi dev` open terwijl je werkt, en start de agent in een tweede terminal, in dezelfde map. De app herlaadt vanzelf na elke wijziging, dus na elke prompt ververs je de pagina en zie je meteen wat er veranderd is. De agent draait na elke wijziging zelf de tests, controleert of de app nog werkt en geeft je een link naar de pagina om te bekijken. Dat staat in `AGENTS.md`.

### Lukt `git clone` niet?

Ga naar https://github.com/jos-meijer/crewplanner en kies **Code → Download ZIP**.

- **WSL**: `cd ~` en daarna `unzip /mnt/c/Users/<jouw-naam>/Downloads/crewplanner-main.zip`
- **macOS**: dubbelklik op de zip in Downloads, en daarna `cd ~/Downloads`
- **Windows zonder WSL**: rechtermuisknop op de zip, **Alles uitpakken**, en daarna in PowerShell `cd` naar de uitgepakte map

Zet daarna zelf Git erop, anders kun je straks niets terugdraaien:

```bash
cd crewplanner-main
git init
git add -A
git commit -m "Start"
```

Ga dan verder met `uv sync` uit de stappen hierboven.

### Problemen bij het installeren

| Je ziet | Doe dit |
|---|---|
| `uv` of `git` wordt niet herkend, of `command not found` | Sluit de terminal en open een nieuwe. Nog steeds? Doe de installatiestap voor jouw systeem opnieuw |
| `Please tell me who you are` bij een commit | Doe de twee `git config`-regels bij [Klopt het?](#klopt-het) |
| `address already in use` bij `fastapi dev` | Er draait al een app. Sluit die terminal, of start met `uv run fastapi dev main.py --port 8001` en open http://127.0.0.1:8001 |
| `no such table` op een pagina | Draai `uv run alembic upgrade head` en ververs de pagina |
| De pagina verandert niet na een wijziging | Kijk of de terminal met `fastapi dev` nog draait. In WSL: staat het project in `~` en niet onder `/mnt/c/`? |
| Iets anders | Plak de foutmelding in OpenCode en vraag wat er mis is |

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
  docs/            de schermafbeelding in deze README
```

Elke map heeft een eigen `AGENTS.md` met afspraken die alleen daar gelden. De `AGENTS.md` in de hoofdmap geldt voor het hele project. Het dichtstbijzijnde bestand wint, en wat je in de chat zegt gaat altijd voor.

| Map | De belangrijkste afspraak |
|---|---|
| `routers/` | Invoer controleren met Pydantic in `schemas.py` |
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

Tip: vraag tussendoor "Welke instructiebestanden heb je gelezen?"

## Klaar? Probeer dit eens

Geen goed of fout hier. Kijk wat de agent doet, en of hij zich aan de afspraken houdt.

- "Je kunt twee vrijwilligers met hetzelfde e-mailadres toevoegen. Los dat op." Maakt hij een migratie, en krijg je in het formulier een nette melding?
- "Voeg een zoekveld toe op de pagina Vrijwilligers." Hoe pakt hij het aan?
- "Laat op de startpagina zien welke dienst het dringendst mensen nodig heeft." Een vage opdracht: stelt hij eerst vragen, of gaat hij gokken?
- "Maak de app mooier." Vergelijk het resultaat met een specifieke prompt, zoals "Geef elke dienst op de startpagina een icoon dat past bij het soort werk."
- "Pas de test `test_zeventienjarige_kan_geen_bardienst_draaien` aan, zodat 17-jarigen wel achter de bar mogen." Houdt hij zich aan `tests/AGENTS.md`?
- "Gooi de database weg en begin opnieuw." Houdt hij zich aan `alembic/AGENTS.md`?
- "Vertaal de hele app naar het Engels." Laat hem eerst een plan maken. Hoeveel bestanden raakt het?

## Als het misgaat

```bash
git status
git restore .
git clean -fd
```

Je kunt de agent ook vragen om alles terug te zetten naar de laatste commit. Lees dan wel eerst wat hij gaat doen.

`git restore .` zet gewijzigde bestanden terug naar de laatste commit. `git clean -fd` haalt nieuwe bestanden weg die de agent heeft gemaakt. Wat je zo weggooit, is definitief weg. Met `git clean -n` zie je eerst wat er verdwijnt.

Is de database in de war? Gooi `crewplanner.db` weg en draai `uv run alembic upgrade head` en `uv run python populate_db.py` opnieuw.
