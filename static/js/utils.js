export function foutmelding(fout) {
  if (typeof fout.detail === "string") {
    return fout.detail;
  }
  if (Array.isArray(fout.detail)) {
    return fout.detail.map((f) => `${f.loc.at(-1)}: ${f.msg}`).join(". ");
  }
  return "Er ging iets mis. Probeer het opnieuw.";
}

export function toonModal(modalId) {
  const modal = bootstrap.Modal.getOrCreateInstance(document.getElementById(modalId));
  modal.show();
  return modal;
}

export function verbergModal(modalId) {
  const modal = bootstrap.Modal.getInstance(document.getElementById(modalId));
  if (modal) modal.hide();
}
