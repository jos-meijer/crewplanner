import { verstuurFormulier, wisFouten } from "./utils.js";

const formulier = document.getElementById("nieuweVrijwilligerForm");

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

document.getElementById("nieuweVrijwilligerModal").addEventListener("hidden.bs.modal", () => wisFouten(formulier));
