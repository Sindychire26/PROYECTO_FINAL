import requests

#Datos que tú ingresas
tema = input("Tema del trabajo: ")
descripcion = input("Caso práctico / descripción: ")

url = "http://localhost:11434/api/generate"

#PROMPT
prompt = f"""
Responde únicamente en español.
Eres un estudiante del SENATI.
Desarrolla un trabajo final completo basado en:

TEMA:
{tema}

CASO PRÁCTICO:
{descripcion}

Estructura obligatoria:

1. Identificación del problema
2. Propuesta de solución
3. Respuestas a preguntas guía (5 preguntas y respuestas)
4. Planificación (cronograma y recursos)
5. Propuesta final
6. Ejecución
7. Control
8. Valoración

Reglas:
- No usar inglés
- No repetir contenido
- Redacción clara
- Nivel estudiante
- Bien organizado

Genera el documento completo listo para presentar.
"""

# Enviar a Ollama
try:
    response = requests.post(url, json={
        "model": "mistral",
        "prompt": prompt,
        "stream": False
    })
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print("Error:", e)
    exit()

data = response.json()
texto = data["response"]

#Mostrar resultado
print("\n📄 DOCUMENTO GENERADO:\n")
print(texto)

#Guardar en archivo .txt
with open("TRABAJO_FINAL.txt", "w", encoding="utf-8") as f:
    f.write(texto)

print("\n✅ Archivo guardado como TRABAJO_FINAL.txt")