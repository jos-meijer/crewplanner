import { haalOp, rij, toonFout } from "./api.js";

const id = document.getElementById("vrijwilliger").dataset.id;

const KLASSEN = {
  "Kan ingedeeld worden": "kan",
  "Kan niet": "kan-niet",
  "Onvoldoende informatie": "onvoldoende",
};

function uitkomst(tekst) {
  const span = document.createElement("span");
  span.textContent = tekst;
  span.className = KLASSEN[tekst];
  return span;
}

try {
  const vrijwilliger = await haalOp(`/api/vrijwilligers/${id}`);
  document.getElementById("naam").textContent = vrijwilliger.naam;
  document.getElementById("gegevens").textContent = [
    `Team ${vrijwilliger.team}`,
    vrijwilliger.leeftijd === null ? "leeftijd onbekend" : `${vrijwilliger.leeftijd} jaar`,
    vrijwilliger.heeft_ehbo ? "met EHBO-diploma" : "zonder EHBO-diploma",
  ].join(" · ");

  const diensten = await haalOp(`/api/vrijwilligers/${id}/diensten`);
  const tabel = document.getElementById("diensten");
  for (const beoordeling of diensten) {
    tabel.append(rij(beoordeling.dienst, uitkomst(beoordeling.uitkomst), beoordeling.reden));
  }
} catch (fout) {
  document.getElementById("naam").textContent = "Vrijwilliger";
  toonFout(fout.message);
}
