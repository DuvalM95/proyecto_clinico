from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    raise ValueError("❌ No se encontró la variable de entorno OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY)

def interpretar_con_ia(estadisticas, conteo):
    prompt = f"""
    Eres un endocrinólogo clínico experto. Interpreta los siguientes datos:

    --- ESTADÍSTICAS ---
    {estadisticas}

    --- FRECUENCIA DE ENFERMEDADES ---
    {conteo}

    Escribe:
    - Hallazgos relevantes
    - Riesgos posibles
    - Patrones endocrinos detectados
    - Recomendaciones clínicas generales
    """

    respuesta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    return respuesta.choices[0].message.content
