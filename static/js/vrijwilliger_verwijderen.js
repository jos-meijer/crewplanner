import { verstuurFormulier, wisFouten } from "./utils.js";

const formulier = document.getElementById("vrijwilligerVerwijderenForm");

formulier.addEventListener("submit", async (event) => {
  event.preventDefault();
  const url = `/api/vrijwilligers/${formulier.dataset.vrijwilliger}`;
  if (await verstuurFormulier(formulier, url, "DELETE")) {
    window.location.href = "/vrijwilligers";
  }
});

formulier.closest(".modal").addEventListener("hidden.bs.modal", () => wisFouten(formulier));
