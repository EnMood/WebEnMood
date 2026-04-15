document.addEventListener("DOMContentLoaded", () => {
  console.log("register.js CARGADO v4");
  
  emailjs.init({
    publicKey: "gqoI7RZSZLD_zrsL2",
  });
  console.log("EmailJS v4 inicializado");

  const form = document.getElementById("registerForm");
  const formMessage = document.getElementById("registerMessage");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    console.log("Submit interceptado");

    const userName = document.getElementById("registerUser").value.trim();
    const userEmail = document.getElementById("registerEmail").value.trim();
    const userPassword = document.getElementById("registerPass").value.trim();

    if (!userName || !userEmail || !userPassword) {
      formMessage.style.display = "block";
      formMessage.textContent = "Completa todos los campos.";
      formMessage.style.background = "rgba(255, 160, 160, 0.18)";
      formMessage.style.borderColor = "#ff6b6b";
      return;
    }

    formMessage.style.display = "none";

    try {
      console.log("Enviando email...");
      const response = await emailjs.sendForm(
        "service_6p4q4k3",
        "template_sh3rvy6",  // Tu template registro
        "#registerForm"
      );

      console.log("Email OK:", response);
      
      // COMPATIBLE CON TU LOGIN: enmood_usuarios
      const usuarios = JSON.parse(localStorage.getItem("enmood_usuarios") || "[]");
      usuarios.push({
        username: userName,
        pass: userPassword
      });
      localStorage.setItem("enmood_usuarios", JSON.stringify(usuarios));
      console.log("Usuario guardado para login:", userName);
      
      // Tu sistema original
      localStorage.setItem("enmood_user", JSON.stringify({ name: userName, email: userEmail }));
      
      formMessage.style.display = "block";
      formMessage.style.background = "rgba(156, 174, 169, 0.18)";
      formMessage.style.borderColor = "var(--verde-salvia)";
      form.reset();
      
      setTimeout(() => window.location.href = "login.html", 2000);

    } catch (error) {
      console.error("Error:", error);
      formMessage.style.display = "block";
      formMessage.textContent = "Error envío. Revisa template ID.";
      formMessage.style.background = "rgba(255, 160, 160, 0.18)";
      formMessage.style.borderColor = "#ff6b6b";
    }
  });
});