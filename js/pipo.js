// ── Configuración Groq ────────────────────────────────
const GROQ_API_KEY = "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"; // 🔑 Pega aquí tu key de console.groq.com

// Historial de conversación para que Pipo recuerde el contexto
const chatHistory = [];

// Personalidad de Pipo
const SYSTEM_PROMPT = `Eres Pipo, el asistente de apoyo emocional de EnMood, una plataforma de salud mental para jóvenes universitarios españoles.
Tu tono es cálido, cercano, empático y sin tecnicismos. Hablas en español informal pero respetuoso (tuteo).
Nunca das diagnósticos médicos ni reemplazas a un profesional. Si detectas una crisis seria, animas amablemente a buscar ayuda profesional.
Tus respuestas son cortas (2-4 frases máximo) para que se lean bien en el chat.
No uses emojis en exceso. Escucha activamente y haz preguntas cuando sea útil.`;

// ── Función principal ─────────────────────────────────
async function getGeminiReply(userMessage) {
  // Añadir mensaje del usuario al historial
  chatHistory.push({
    role: "user",
    content: userMessage
  });

  const response = await fetch("https://api.groq.com/openai/v1/chat/completions", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${GROQ_API_KEY}`
    },
    body: JSON.stringify({
      model: "llama-3.3-70b-versatile", // Modelo gratuito y potente
      messages: [
        { role: "system", content: SYSTEM_PROMPT },
        ...chatHistory
      ],
      max_tokens: 300,
      temperature: 0.8
    })
  });

  if (!response.ok) {
    const err = await response.json();
    console.error("Error Groq:", err);
    throw new Error("Error en la API de Groq");
  }

  const data = await response.json();
  const reply = data.choices?.[0]?.message?.content || "No he podido responder, inténtalo de nuevo.";

  // Guardar respuesta de Pipo en el historial
  chatHistory.push({
    role: "assistant",
    content: reply
  });

  return reply;
}