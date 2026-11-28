const themaTekst = { light: "🌝 Licht", dark: "🌚 Donker", auto: "🌗 Auto" };

function zetThema(thema) {
  if (thema === "auto") {
    const donker = window.matchMedia("(prefers-color-scheme: dark)").matches;
    document.documentElement.setAttribute("data-bs-theme", donker ? "dark" : "light");
  } else {
    document.documentElement.setAttribute("data-bs-theme", thema);
  }
  try {
    localStorage.setItem("theme", thema);
  } catch {}
  document.getElementById("bd-theme-text").textContent = themaTekst[thema];
}

document.querySelectorAll("[data-bs-theme-value]").forEach((knop) => {
  knop.addEventListener("click", () => zetThema(knop.getAttribute("data-bs-theme-value")));
});

let opgeslagen = "auto";
try {
  opgeslagen = localStorage.getItem("theme") || "auto";
} catch {}
zetThema(opgeslagen);
