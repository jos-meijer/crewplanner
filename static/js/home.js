import { haalOp, link, rij } from "./api.js";

const tabel = document.getElementById("vrijwilligers");
const vrijwilligers = await haalOp("/api/vrijwilligers");

tabel.replaceChildren();
for (const vrijwilliger of vrijwilligers) {
  tabel.append(
    rij(
      link(vrijwilliger.naam, `/vrijwilligers/${vrijwilliger.id}`),
      vrijwilliger.team,
      vrijwilliger.leeftijd ?? "onbekend",
    ),
  );
}
if (vrijwilligers.length === 0) {
  tabel.append(rij("Nog geen vrijwilligers."));
}
