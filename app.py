import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.ia import interpretar_con_ia


st.title("🧬 Registro Clínico Inteligente")

# Inicializar almacenamiento en sesión
if "pacientes" not in st.session_state:
    st.session_state.pacientes = []

st.subheader("➕ Ingresar datos del paciente")

# --- CAMPOS ---
edad = st.number_input("Edad", min_value=1, max_value=120)

sexo = st.selectbox("Sexo", ["Masculino", "Femenino"])

actividad = st.selectbox("Actividad física", [
    "Nunca",
    "Ocasional",
    "Regular",
    "Casi siempre",
    "Diario"
])

alimentacion = st.selectbox("Buena alimentación", [
    "Muy mala", "Mala", "Regular", "Buena", "Excelente"
])

horas_sueno = st.number_input("Horas de sueño por día", min_value=0.0, max_value=24.0, step=0.5)

diagnostico = st.selectbox("Diagnóstico", [
    "Sano",
    "Diabetes Tipo 2",
    "Prediabetes",
    "Hipotiroidismo",
    "Hipertiroidismo",
    "Resistencia a la insulina",
])

# --- BOTÓN PARA AGREGAR ---
if st.button("Agregar paciente"):
    st.session_state.pacientes.append({
        "Edad": edad,
        "Sexo": sexo,
        "Actividad física": actividad,
        "Alimentación": alimentacion,
        "Horas de sueño": horas_sueno,
        "Diagnóstico": diagnostico
    })
    st.success("Paciente agregado correctamente")

# --- MOSTRAR PACIENTES ---
if st.session_state.pacientes:
    st.subheader("📁 Pacientes registrados")
    df = pd.DataFrame(st.session_state.pacientes)
    st.dataframe(df)

    # --- ANÁLISIS ---
    if st.button("Generar análisis"):
        st.subheader("📊 Estadísticas del grupo")

        # Estadísticas personalizadas
        stats = {
            "Promedio de edad": df["Edad"].mean(),
            "Promedio de horas de sueño": df["Horas de sueño"].mean(),
        }

        st.write(stats)

        # ---- GRÁFICOS ----

        # Gráfico de actividad física
        fig1, ax1 = plt.subplots()
        df["Actividad física"].value_counts().plot(kind="bar", ax=ax1)
        ax1.set_title("Frecuencia de actividad física")
        st.pyplot(fig1)

        # Gráfico de alimentación
        fig2, ax2 = plt.subplots()
        df["Alimentación"].value_counts().plot(kind="pie", autopct='%1.1f%%', ax=ax2)
        ax2.set_title("Calidad de alimentación")
        st.pyplot(fig2)

        # Gráfico de horas de sueño
        fig3, ax3 = plt.subplots()
        ax3.hist(df["Horas de sueño"])
        ax3.set_title("Distribución de horas de sueño")
        st.pyplot(fig3)

        # ---- IA ----
        st.subheader("🧠 Interpretación por IA")
        interpretacion = interpretar_con_ia(stats, df["Diagnóstico"].value_counts().to_dict())
        st.write(interpretacion)
