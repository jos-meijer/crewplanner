import { verstuurFormulier, wisFouten } from "./utils.js";

const formulier = document.getElementById("nieuweVrijwilligerForm");
const modal = document.getElementById("nieuweVrijwilligerModal");
const teamKeuze = document.getElementById("team");

modal.addEventListener("show.bs.modal", async () => {
  try {
    const response = await fetch("/api/teams");
    const teams = await response.json();
    const huidigTeam = window.location.pathname.match(/^\/teams\/([^/]+)/)?.[1];
    teamKeuze.replaceChildren(
      ...teams.map((team) => new Option(team.naam.charAt(0).toUpperCase() + team.naam.slice(1), team.naam)),
    );
    if (huidigTeam) {
      teamKeuze.value = decodeURIComponent(huidigTeam);
    }
  } catch {
    teamKeuze.replaceChildren();
  }
});

formulier.addEventListener("submit", async (event) => {
  event.preventDefault();
  const velden = new FormData(formulier);
  const leeftijd = velden.get("leeftijd");
  const gegevens = {
    naam: velden.get("naam"),
    email: velden.get("email"),
    team: velden.get("team"),
    leeftijd: leeftijd ? Number(leeftijd) : null,
    heeft_ehbo: velden.has("heeft_ehbo"),
  };

  const vrijwilliger = await verstuurFormulier(formulier, "/api/vrijwilligers", "POST", gegevens);
  if (vrijwilliger) {
    window.location.href = `/vrijwilligers/${vrijwilliger.id}`;
  }
});

modal.addEventListener("hidden.bs.modal", () => wisFouten(formulier));
