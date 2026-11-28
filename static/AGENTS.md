# Static

- `js/` bevat gewoon JavaScript, zonder framework en zonder build-stap. Het gebruikt alleen Bootstrap, dat al in `layout.html` geladen wordt.
- JavaScript is er voor formulieren, modals en het thema. Roep alleen de eigen API onder `/api` aan.
- Verstuur een formulier met `verstuurFormulier` uit `js/utils.js`. Fouten van de API komen dan vanzelf bij het juiste veld.
- Zet tekst op de pagina met `textContent`, nooit met `innerHTML`.
- Eigen opmaak staat in `css/main.css`, onder het kopje Crewplanner onderaan.
