import pandas as pd

def generar_estadisticas_endocrinas(df):
    estadisticas_numericas = df.describe()
    conteo_enfermedades = df["diagnostico"].value_counts()
    return estadisticas_numericas, conteo_enfermedades
