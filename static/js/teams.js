import { verstuurFormulier, wisFouten } from "./utils.js";

const nieuwTeam = document.getElementById("nieuwTeamForm");
const teamWijzigen = document.getElementById("teamWijzigenForm");
const teamVerwijderen = document.getElementById("teamVerwijderenForm");

nieuwTeam.addEventListener("submit", async (event) => {
  event.preventDefault();
  const team = await verstuurFormulier(nieuwTeam, "/api/teams", "POST", {
    naam: new FormData(nieuwTeam).get("naam"),
  });
  if (team) {
    window.location.href = `/teams/${encodeURIComponent(team.naam)}`;
  }
});

teamWijzigen?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const url = `/api/teams/${encodeURIComponent(teamWijzigen.dataset.team)}`;
  const team = await verstuurFormulier(teamWijzigen, url, "PUT", {
    naam: new FormData(teamWijzigen).get("naam"),
  });
  if (team) {
    window.location.href = `/teams/${encodeURIComponent(team.naam)}`;
  }
});

teamVerwijderen?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const url = `/api/teams/${encodeURIComponent(teamVerwijderen.dataset.team)}`;
  if (await verstuurFormulier(teamVerwijderen, url, "DELETE")) {
    window.location.href = "/teams";
  }
});

for (const formulier of [nieuwTeam, teamWijzigen, teamVerwijderen]) {
  formulier?.closest(".modal").addEventListener("hidden.bs.modal", () => wisFouten(formulier));
}
