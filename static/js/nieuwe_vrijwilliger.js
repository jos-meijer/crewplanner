import { foutmelding, toonModal, verbergModal } from "./utils.js";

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

  try {
    const response = await fetch("/api/vrijwilligers", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(gegevens),
    });
    const data = await response.json();
    verbergModal("nieuweVrijwilligerModal");

    if (!response.ok) {
      document.getElementById("errorMessage").textContent = foutmelding(data);
      toonModal("errorModal");
      return;
    }

    formulier.reset();
    document.getElementById("successMessage").textContent = `${data.naam} is toegevoegd aan team ${data.team}.`;
    toonModal("successModal");
    document.getElementById("successModal").addEventListener(
      "hidden.bs.modal",
      () => {
        window.location.href = `/vrijwilligers/${data.id}`;
      },
      { once: true },
    );
  } catch {
    document.getElementById("errorMessage").textContent = "Geen verbinding met de server. Probeer het opnieuw.";
    toonModal("errorModal");
  }
});
