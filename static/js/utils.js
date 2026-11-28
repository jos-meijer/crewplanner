export async function verstuurFormulier(formulier, url, method, gegevens) {
  wisFouten(formulier);
  const knop = formulier.querySelector("[type=submit]");
  knop.disabled = true;
  try {
    const response = await fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(gegevens),
    });
    const data = await response.json().catch(() => ({}));
    if (response.ok) {
      return data;
    }
    toonFouten(formulier, data);
  } catch {
    toonAlgemeneFout(formulier, "Er is geen verbinding met de server. Probeer het opnieuw.");
  } finally {
    knop.disabled = false;
  }
  return null;
}

export function wisFouten(formulier) {
  formulier.querySelectorAll(".is-invalid").forEach(wisVeldfout);
  const algemeen = formulier.querySelector("[data-formulierfout]");
  algemeen.textContent = "";
  algemeen.classList.add("d-none");
}

function toonFouten(formulier, fout) {
  if (!Array.isArray(fout.detail)) {
    toonAlgemeneFout(formulier, typeof fout.detail === "string" ? fout.detail : "Er ging iets mis. Probeer het opnieuw.");
    return;
  }
  const overig = [];
  for (const { loc, msg } of fout.detail) {
    const veld = formulier.elements[loc.at(-1)];
    const melding = veld?.parentElement.querySelector(".invalid-feedback");
    if (melding) {
      veld.classList.add("is-invalid");
      veld.setAttribute("aria-invalid", "true");
      melding.textContent = msg;
      veld.addEventListener("input", () => wisVeldfout(veld), { once: true });
    } else {
      overig.push(msg);
    }
  }
  if (overig.length) {
    toonAlgemeneFout(formulier, overig.join(" "));
  }
  formulier.querySelector(".is-invalid")?.focus();
}

function wisVeldfout(veld) {
  veld.classList.remove("is-invalid");
  veld.removeAttribute("aria-invalid");
}

function toonAlgemeneFout(formulier, tekst) {
  const algemeen = formulier.querySelector("[data-formulierfout]");
  algemeen.textContent = tekst;
  algemeen.classList.remove("d-none");
}
