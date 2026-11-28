export async function haalOp(url) {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(await foutmelding(response));
  }
  return response.json();
}

export async function verstuur(url, gegevens) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(gegevens),
  });
  if (!response.ok) {
    throw new Error(await foutmelding(response));
  }
  return response.json();
}

async function foutmelding(response) {
  const data = await response.json().catch(() => ({}));
  if (Array.isArray(data.detail)) {
    return data.detail.map((fout) => `${fout.loc.at(-1)}: ${fout.msg}`).join(", ");
  }
  return data.detail || `Er ging iets mis (${response.status})`;
}

export function rij(...cellen) {
  const tr = document.createElement("tr");
  for (const inhoud of cellen) {
    const td = document.createElement("td");
    td.append(inhoud);
    tr.append(td);
  }
  return tr;
}

export function link(tekst, href) {
  const a = document.createElement("a");
  a.textContent = tekst;
  a.href = href;
  return a;
}

export function toonFout(melding) {
  const fout = document.getElementById("fout");
  fout.textContent = melding;
  fout.hidden = false;
}
