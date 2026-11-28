import { toonFout, verstuur } from "./api.js";

const formulier = document.getElementById("formulier");

formulier.addEventListener("submit", async (event) => {
  event.preventDefault();
  const velden = new FormData(formulier);
  const leeftijd = velden.get("leeftijd");

  try {
    const vrijwilliger = await verstuur("/api/vrijwilligers", {
      naam: velden.get("naam"),
      email: velden.get("email"),
      team: velden.get("team"),
      leeftijd: leeftijd ? Number(leeftijd) : null,
      heeft_ehbo: velden.has("heeft_ehbo"),
    });
    window.location.href = `/vrijwilligers/${vrijwilliger.id}`;
  } catch (fout) {
    toonFout(fout.message);
  }
});
