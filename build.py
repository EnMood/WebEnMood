import os

header_html = """
  <!-- BOTÓN CHAT REDONDO -->
  <div id="chat-toggle">
    <img src="enmood1.png" alt="chat" />
  </div>

  <!-- VENTANA CHAT -->
  <div id="chat-window">
    <div id="chat-header" style="display: flex; align-items: center; justify-content: space-between;">
      <div style="display: flex; align-items: center; gap: 10px;">
        <img src="enmood1.png" alt="Pipo" style="width: 30px; height: 30px; border-radius: 50%; background: white; padding: 2px;">
        <span>Pipo</span>
      </div>
      <button onclick="document.getElementById('chat-window').style.display='none'" style="background:none;border:none;color:white;cursor:pointer;font-size:1.2rem;">✖</button>
    </div>

    <div id="chat-messages">
      <div class="bot-msg">Hola 👋 ¿Cómo te sientes hoy?</div>
    </div>

    <div id="chat-input">
      <input type="text" id="userInput" placeholder="Escribe aquí..." />
      <button onclick="sendMessage()">➤</button>
    </div>
  </div>

  <!-- HEADER -->
  <header class="mein-header">
    <div class="logo">
      <a href="indiceweb.html" style="text-decoration:none; display:flex; align-items:center; gap:0.75rem; color:inherit;">
        <img src="enmood1.png" alt="EnMood" class="logo-img" />
        <span class="logo-text">EnMood</span>
      </a>
    </div>

    <nav class="main-nav">
      <a href="indiceweb.html">Inicio</a>
      <a href="quienes.html">Quiénes somos</a>
      <a href="psicologos.html">Psicólogos</a>

      <div class="dropdown">
        <a href="contenidos.html" class="dropdown-toggle">Contenidos ▼</a>
        <div class="dropdown-menu">
          <a href="contenidos.html#articulos">Artículos</a>
          <a href="contenidos.html#testimonios">Testimonios</a>
        </div>
      </div>

      <a href="foro.html">Foro</a>
    </nav>

    <div class="user-login" id="userStatus" onclick="handleLogin()">Iniciar Sesión</div>
  </header>
"""

footer_html = """
  <!-- FOOTER -->
  <footer>
    <div class="footer-content">
      <div class="footer-section">
        <h3>EnMood</h3>
        <p>Tu espacio seguro para cuidar tu salud mental.</p>
      </div>
      <div class="footer-section">
        <h3>Secciones</h3>
        <a href="indiceweb.html">Inicio</a>
        <a href="quienes.html">Quiénes somos</a>
        <a href="psicologos.html">Psicólogos</a>
        <a href="contenidos.html">Contenidos</a>
        <a href="foro.html">Foro</a>
      </div>
      <div class="footer-section">
        <h3>Ayuda urgente</h3>
        <a href="tel:112">112 Emergencias</a>
        <a href="tel:717003717">Teléfono Esperanza<br />717 003 717</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 EnMood. No sustituye atención profesional. Urgencias: 112</p>
    </div>
  </footer>

  <script>
    document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
      anchor.addEventListener("click", (e) => {
        const targetId = anchor.getAttribute("href");
        if(targetId.length > 1) {
            const targetElement = document.querySelector(targetId);
            if(targetElement) {
              e.preventDefault();
              targetElement.scrollIntoView({ behavior: "smooth" });
            }
        }
      });
    });

    const navLinks = document.querySelectorAll(".main-nav a:not(.dropdown-toggle)");
    const dropdownToggle = document.querySelector(".dropdown-toggle");
    const dropdownMenu = document.querySelector(".dropdown-menu");

    if (dropdownToggle) {
        dropdownToggle.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          dropdownMenu.classList.toggle("open");
        });
    }

    document.addEventListener("click", () => {
      if (dropdownMenu) dropdownMenu.classList.remove("open");
    });

    const chatToggle = document.getElementById("chat-toggle");
    if (chatToggle) {
        chatToggle.addEventListener("click", () => {
          const chat = document.getElementById("chat-window");
          chat.style.display = chat.style.display === "flex" ? "none" : "flex";
        });
    }

    function sendMessage() {
      const input = document.getElementById("userInput");
      const text = input.value.trim();
      if (!text) return;

      const messages = document.getElementById("chat-messages");
      messages.innerHTML += `<div class="user-msg">${text}</div>`;
      input.value = "";
      setTimeout(() => {
        const respuesta = "Gracias por compartirlo. Estoy aquí para escucharte.";
        messages.innerHTML += `<div class="bot-msg">${respuesta}</div>`;
        messages.scrollTop = messages.scrollHeight;
      }, 500);
    }

    function handleLogin() {
      const btn = document.getElementById("userStatus");
      if (btn.innerText === "Iniciar Sesión" || btn.innerText.includes("Iniciar")) {
        const nombre = prompt("¿Cómo te llamas?");
        if (nombre && nombre.trim() !== "") {
          btn.innerText = "Hola, " + nombre;
          btn.classList.add("logged-in");
        }
      } else {
        if (confirm("¿Quieres cerrar sesión?")) {
          btn.innerText = "Iniciar Sesión";
          btn.classList.remove("logged-in");
        }
      }
    }
  </script>
</body>
</html>
"""

def make_page(filename, title, content):
    html = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} - EnMood</title>
  <link rel="stylesheet" href="estilo.css" />
</head>
<body style="padding-top: 80px;">
{header_html}
{content}
{footer_html}
"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)

hero_content = """
  <!-- HERO -->
  <section class="hero" style="min-height: calc(100vh - 80px); padding-top: 40px;">
    <div class="hero-content">
      <div class="hero-badge">EnMood</div>
      <h1>Un refugio mental con Pipo</h1>
      <p>
        Contenido real y apoyo profesional. Pipo te acompaña paso a paso sin juicios.
      </p>
      <div style="display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; margin-top: 2rem;">
        <a class="btn-primary" href="contenidos.html">Explorar contenidos</a>
        <a class="btn-secondary" href="foro.html">Entrar al foro</a>
      </div>
    </div>
  </section>
"""

quienes_content = """
  <section id="quienes" class="section" style="min-height: calc(100vh - 80px); display: flex; align-items: center;">
    <div class="section-inner">
      <h2>¿Quiénes somos?</h2>
      <p>
        Somos un equipo joven que crea espacios seguros para hablar de salud
        mental sin tabúes. Todo lo que encontrarás aquí está pensado para ti.
      </p>
      <p>Nuestra misión es ayudar a la juventud a encontrar recursos útiles, apoyo cercano y profesionales que entiendan la realidad de hoy en día.</p>
    </div>
  </section>
"""

psicologos_content = """
  <section id="psicologos" class="section" style="min-height: calc(100vh - 80px);">
    <div class="section-inner" style="max-width: 1200px;">
      <h2>Psicólogos especializados</h2>
      <p>
        Equipo profesional joven que entiende tus preocupaciones y te acompaña
        con lenguaje cercano.
      </p>
      <div class="psychologists-grid">
        <div class="psy-card">
          <div class="psy-avatar" style="background-image: url('https://i.pravatar.cc/150?img=47')"></div>
          <h3>Dra. Laura</h3>
          <span class="psy-tag">Ansiedad y Estrés</span>
          <p>Especialista en técnicas para la gestión del estrés.</p>
        </div>
        <div class="psy-card">
          <div class="psy-avatar" style="background-image: url('https://i.pravatar.cc/150?img=11')"></div>
          <h3>Lic. Marcos</h3>
          <span class="psy-tag">Autoestima</span>
          <p>Acompañamiento en la mejora de la autoconfianza y la asertividad.</p>
        </div>
        <div class="psy-card">
          <div class="psy-avatar" style="background-image: url('https://i.pravatar.cc/150?img=32')"></div>
          <h3>Dra. Elena</h3>
          <span class="psy-tag">Relaciones</span>
          <p>Terapia enfocada en resolución de conflictos y terapia de pareja.</p>
        </div>
      </div>
    </div>
  </section>
"""

contenidos_content = """
  <section id="contenidos" class="section" style="min-height: calc(100vh - 80px);">
    <div class="section-inner">
      <h2>Contenidos reales</h2>
      <p>
        Artículos, testimonios y recursos pensados para jóvenes como tú, sin tecnicismos ni rollos.
      </p>
      
      <div id="articulos" style="margin-top: 4rem; text-align: left;">
        <h3 style="font-size: 2rem; color: var(--cafe); margin-bottom: 2rem;">Artículos Destacados</h3>
        <div style="background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); margin-bottom: 2rem;">
          <h4>Cómo manejar la ansiedad en exámenes</h4>
          <p style="margin-top: 1rem; font-size: 1rem;">Técnicas de respiración y organización para evitar bloqueos durante los exámenes finales...</p>
        </div>
        <div style="background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.05);">
          <h4>El impacto de las redes sociales en el autoestima</h4>
          <p style="margin-top: 1rem; font-size: 1rem;">Hablemos sobre los filtros, los likes y cómo afecta a nuestra percepción de nosotros mismos.</p>
        </div>
      </div>

      <div id="testimonios" style="margin-top: 5rem; text-align: left;">
        <h3 style="font-size: 2rem; color: var(--cafe); margin-bottom: 2rem;">Testimonios</h3>
        <div style="background: rgba(168,213,186,0.15); padding: 2rem; border-radius: 20px; border-left: 5px solid var(--savia);">
          <p style="font-style: italic;">"EnMood me ayudó a encontrar la terapia adecuada cuando más lo necesitaba. ¡Gracias!" - María, 21</p>
        </div>
      </div>

    </div>
  </section>
"""

foro_content = """
  <section id="foro" class="section" style="min-height: calc(100vh - 80px); display: flex; align-items: center;">
    <div class="section-inner">
      <h2>Foro de apoyo</h2>
      <p>
        Habla con gente que entiende lo que sientes. Espacio 100% seguro y anónimo.
      </p>
      <div style="background: white; padding: 3rem; border-radius: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); margin-top: 2rem;">
        <p style="font-size: 1.2rem; margin-bottom: 2rem;">Regístrate para poder participar en los hilos de conversación.</p>
        <button class="btn-primary" onclick="handleLogin()">Únete a la comunidad</button>
      </div>
    </div>
  </section>
"""

make_page('indiceweb.html', 'Inicio', hero_content)
make_page('quienes.html', 'Quiénes somos', quienes_content)
make_page('psicologos.html', 'Psicólogos', psicologos_content)
make_page('contenidos.html', 'Contenidos', contenidos_content)
make_page('foro.html', 'Foro', foro_content)

with open('estilo.css', 'r', encoding='utf-8') as f:
    css = f.read()

if '.btn-primary' not in css:
    with open('estilo.css', 'a', encoding='utf-8') as f:
        f.write('''
/* --- NUEVOS BOTONES HERO --- */
.btn-primary {
    display: inline-block;
    padding: 1rem 2.5rem;
    background: linear-gradient(135deg, var(--savia), var(--verde-menta));
    color: white;
    border-radius: 50px;
    font-weight: 700;
    font-size: 1.1rem;
    text-decoration: none;
    box-shadow: 0 10px 30px rgba(168,213,186,0.4);
    transition: all 0.3s ease;
    border: none;
    cursor: pointer;
}
.btn-primary:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(168,213,186,0.6);
    color: white;
}

.btn-secondary {
    display: inline-block;
    padding: 1rem 2.5rem;
    background: transparent;
    color: var(--cafe);
    border: 2px solid var(--savia);
    border-radius: 50px;
    font-weight: 700;
    font-size: 1.1rem;
    text-decoration: none;
    box-shadow: 0 10px 30px rgba(0,0,0,0.05);
    transition: all 0.3s ease;
    cursor: pointer;
}
.btn-secondary:hover {
    background: var(--savia);
    color: white;
    transform: translateY(-5px);
}
''')

print("Páginas HTML generadas con éxito y CSS actualizado.")
