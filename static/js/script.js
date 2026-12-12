async function vaiAlMenu() {
  const res = await fetch("/api/vai-menu");
  const json = await res.json();
  window.location.href = json.pagina;
}

document.getElementById("menu").addEventListener("click", vaiAlMenu);