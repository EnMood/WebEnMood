// enmood-cookie-banner.js
(function () {
  const COOKIE_KEY = "enmood-cookie-consent";

  // Si ya aceptó antes, no hacemos nada
  if (localStorage.getItem(COOKIE_KEY) === "accepted") {
    return;
  }

  // Crear el banner
  const banner = document.createElement("div");
  banner.className = "enmood-cookie-banner";
  banner.style.cssText = `
    position: fixed;
    bottom: 0;
    left: 5%;
    right: 5%;
    background-color: #efe6dd;
    border: 1px solid #4b423c;
    border-radius: 20px;
    padding: 20px 25px;
    box-shadow: 0 10px 30px rgba(75, 66, 60, 0.1);
    z-index: 9999;
    font-family: 'Outfit', sans-serif;
    font-size: 14px;
    line-height: 1.5;
  `;

  banner.innerHTML = `
    <div class="cookie-text">
      <h4 style="margin: 0 0 8px 0; font-size: 1.2rem; font-weight: 600;">
        Usamos cookies 🍪
      </h4>
      <p style="margin: 0;">
        Utilizamos cookies propias y de terceros para mejorar tu experiencia y analizar el tráfico.
        Si continúas navegando o pulsas en "Aceptar", consideramos que aceptas su uso.
      </p>
    </div>
    <div class="cookie-actions" style="display: flex; gap: 10px; margin-top: 12px;">
      <button id="cookie-config-btn" style="
        background-color: #9caea9;
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 50px;
        cursor: pointer;
        font-size: 0.95rem;
      ">Configurar</button>
      <button id="cookie-accept-btn" style="
        background-color: #c8a696;
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 50px;
        cursor: pointer;
        font-size: 0.95rem;
      ">Aceptar todas</button>
    </div>
  `;

  document.body.appendChild(banner);

  document.getElementById("cookie-accept-btn").addEventListener("click", () => {
    localStorage.setItem(COOKIE_KEY, "accepted");
    banner.remove();
  });

  document.getElementById("cookie-config-btn").addEventListener("click", () => {
    window.location.href = "cookies.html";
  });
})();
