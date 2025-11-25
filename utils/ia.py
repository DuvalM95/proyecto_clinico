from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def interpretar_con_ia(stats, diagnosticos):
    prompt = f"""
    Analiza estas estadísticas de pacientes:

    Estadísticas:
    {stats}

    Diagnósticos del grupo:
    {diagnosticos}

    Proporciona una interpretación médica clara, breve y útil.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Eres un médico especialista en interpretación de indicadores clínicos de enfermedades endocrinas."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

