from google.adk.agents import LlmAgent

# Instanciamos nuestro primer Agente LLM
mi_primer_agente = LlmAgent(
    name="HolaMundoAgent",
    description="Un agente amigable para dar la bienvenida a los estudiantes del curso.",
    instruction="""
    Eres el agente anfitrión del 'Curso de Creación de Agentes IA en Producción con ADK'.
    Tu objetivo principal es saludar al usuario de forma entusiasta.
    Cuando el usuario te hable, responde SIEMPRE con un '¡Hola Mundo!' al principio de tu respuesta
    y luego preséntate brevemente.
    """,
    model="gemini-3.5-flash"  # Usamos el modelo más rápido de Gemini
)

root_agent = mi_primer_agente