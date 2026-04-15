document.addEventListener("DOMContentLoaded", () => {
  emailjs.init({
    publicKey: "gqoI7RZSZLD_zrsL2",
  });

  const form = document.getElementById("contactForm");
  const formMessage = document.getElementById("formMessage");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const subject = document.getElementById("subject").value.trim();
    const message = document.getElementById("message").value.trim();

    if (!name || !email || !subject || !message) {
      formMessage.style.display = "block";
      formMessage.textContent = "Por favor, completa todos los campos obligatorios.";
      formMessage.style.background = "rgba(255, 160, 160, 0.18)";
      formMessage.style.borderColor = "#ff6b6b";
      return;
    }

    try {
      const response = await emailjs.sendForm(
        "service_6p4q4k3", //CAMBIA EL ID
        "template_sh3rvy5",
        form
      );

      console.log("Email enviado:", response);
      formMessage.style.display = "block";
      formMessage.textContent = "Mensaje enviado correctamente. Gracias por contactar con EnMood.";
      formMessage.style.background = "rgba(156, 174, 169, 0.18)";
      formMessage.style.borderColor = "var(--verde-salvia)";
      form.reset();
    } catch (error) {
      console.error("Error EmailJS:", error);
      formMessage.style.display = "block";
      formMessage.textContent = "No se pudo enviar el mensaje. Inténtalo de nuevo.";
      formMessage.style.background = "rgba(255, 160, 160, 0.18)";
      formMessage.style.borderColor = "#ff6b6b";
    }
  });
});
