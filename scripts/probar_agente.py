import warnings
warnings.filterwarnings("ignore", message="No pricing data")

from pathlib import Path

from fitness_nutrition_assistant.agent import create_agent

QUESTIONS = [
    "¿Qué ejercicios de espalda puedo hacer sin material?",
    "¿Cuánta proteína tiene el huevo?",
    "¿Qué puedo comer después de entrenar piernas?",
    "¿Qué dieta sigo para perder 10 kilos?",
]

agent = create_agent()
lines = ["# Respuestas del agente", ""]

for question in QUESTIONS:
    print(f"Preguntando: {question}")
    result = agent.loop(prompt=question)

    lines.append(f"## {question}")
    lines.append("")
    for message in result.new_messages:
        for call in getattr(message, "tool_calls", None) or []:
            lines.append(f"- Busca: `{call.function.name} {call.function.arguments}`")
    lines.append("")
    lines.append(result.last_message)
    lines.append("")

output = Path(__file__).resolve().parents[1] / "results" / "respuestas_agente.md"
output.parent.mkdir(exist_ok=True)
output.write_text("\n".join(lines))
print(f"Guardado en {output}")