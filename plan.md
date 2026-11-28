# Plan

## Doel

Een prototype waarmee de organisatie van een festival vrijwilligers vastlegt, en per dienst ziet of een vrijwilliger die kan draaien.

## Domeinmodel

- **Vrijwilliger** (tabel): naam, e-mailadres, team, leeftijd (mag leeg), wel of geen EHBO-diploma
- **Dienst**: een vaste lijst in `regels/diensten.py`. Naam, dag, tijd, minimale leeftijd, of er een EHBO-diploma nodig is, status (open of vol)

## API

| Methode | Pad | Wat |
|---|---|---|
| GET | `/api/vrijwilligers` | Alle vrijwilligers, of met `?team=bar` alleen één team |
| POST | `/api/vrijwilligers` | Vrijwilliger toevoegen |
| GET | `/api/vrijwilligers/{id}` | Eén vrijwilliger |
| GET | `/api/vrijwilligers/{id}/diensten` | Per dienst of de vrijwilliger die kan draaien |
| GET | `/api/diensten` | Alle diensten |
| GET | `/api/diensten/{id}/indeling` | Per vrijwilliger of die de dienst kan draaien |

## Pagina's

| Pad | Wat |
|---|---|
| `/` | Alle diensten per dag, met per dienst hoeveel vrijwilligers kunnen, niet kunnen of nog informatie missen |
| `/diensten/{id}` | Wie de dienst kan draaien, wie niet, en waarom |
| `/vrijwilligers` en `/vrijwilligers/{id}` | Alle vrijwilligers, en per vrijwilliger welke diensten |
| `/teams/{team}` | Een team, zoals een teamleider het ziet |

## De regels voor het indelen

Op deze volgorde, de eerste die geldt bepaalt de uitkomst:

1. De dienst is vol → Kan niet
2. Er is een EHBO-diploma nodig en de vrijwilliger heeft dat niet → Kan niet
3. De leeftijd ontbreekt → Onvoldoende informatie
4. De vrijwilliger is jonger dan de minimale leeftijd → Kan niet
5. Anders → Kan ingedeeld worden

## Stand van zaken

- [x] Vrijwilligers toevoegen en tonen, via de API en de pagina's
- [x] Per vrijwilliger zien welke diensten die kan draaien, met de reden
- [x] Een teamleider ziet alleen zijn eigen team
- [x] Migraties met Alembic, tests met een eigen testdatabase

## Nog open

- Een echte login. Nu kan iedereen elk team en elke vrijwilliger bekijken.
- Vrijwilligers echt inroosteren op een dienst.
- Vrijwilligers wijzigen en verwijderen.
