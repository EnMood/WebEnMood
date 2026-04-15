document.addEventListener("DOMContentLoaded", () => {
  const btn = document.getElementById("loginBtn");
  if (!btn) return;

  const raw = localStorage.getItem("enmood_current_user");
  const logged = localStorage.getItem("enmood_logged_in") === "true";

  // Función auxiliar: extrae el nombre sea cual sea el formato guardado
  function getUsername(raw) {
    if (!raw) return null;
    try {
      const parsed = JSON.parse(raw);
      // Si es objeto { username: "Paula" }
      if (typeof parsed === "object" && parsed.username) return parsed.username;
      // Si era un string JSON "Paula"
      if (typeof parsed === "string") return parsed;
    } catch (e) {
      // Era un string plano sin comillas
      return raw;
    }
    return raw;
  }

  if (logged && raw) {
    const name = getUsername(raw);
    btn.textContent = "Hola, " + name;
    btn.classList.add("logged-in");
  } else {
    btn.textContent = "Iniciar Sesión";
    btn.classList.remove("logged-in");
  }

  btn.addEventListener("click", () => {
    if (localStorage.getItem("enmood_logged_in") === "true") {
      if (confirm("¿Quieres cerrar sesión?")) {
        localStorage.removeItem("enmood_current_user");
        localStorage.removeItem("enmood_logged_in");
        btn.textContent = "Iniciar Sesión";
        btn.classList.remove("logged-in");
      }
    }
  });
});