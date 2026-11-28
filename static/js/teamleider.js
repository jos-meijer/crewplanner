import { haalOp, link, rij } from "./api.js";

const keuze = document.getElementById("team");

async function toonTeam() {
  const team = keuze.value;
  const leden = await haalOp(`/api/vrijwilligers?team=${encodeURIComponent(team)}`);

  document.getElementById("kop").textContent = `Team ${team}`;
  const tabel = document.getElementById("teamleden");
  tabel.replaceChildren();
  for (const lid of leden) {
    tabel.append(rij(link(lid.naam, `/vrijwilligers/${lid.id}`), lid.email));
  }
  if (leden.length === 0) {
    tabel.append(rij("Nog niemand in dit team."));
  }
}

keuze.addEventListener("change", toonTeam);
toonTeam();
