import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.estadisticas import generar_estadisticas_endocrinas
from utils.ia import interpretar_con_ia

st.title("🧬 Registro Clínico Endocrino con IA")

# Inicializar almacenamiento en sesión
if "pacientes" not in st.session_state:
    st.session_state.pacientes = []

st.subheader("➕ Ingresar datos del paciente")

# Campos de entrada
edad = st.number_input("Edad", min_value=1, max_value=120)
sexo = st.selectbox("Sexo", ["M", "F"])
glucosa = st.number_input("Glucosa (mg/dL)", min_value=1)
hba1c = st.number_input("HbA1c (%)", min_value=1.0)
tsh = st.number_input("TSH (mUI/L)", min_value=0.0)
t4 = st.number_input("T4 Libre (ng/dL)", min_value=0.0)
insulina = st.number_input("Insulina (uIU/mL)", min_value=0.0)
diagnostico = st.selectbox("Diagnóstico", [
    "Sano",
    "Diabetes Tipo 2",
    "Prediabetes",
    "Hipotiroidismo",
    "Hipertiroidismo",
    "Resistencia a la insulina",
])

# Botón para agregar
if st.button("Agregar paciente"):
    st.session_state.pacientes.append({
        "edad": edad,
        "sexo": sexo,
        "glucosa": glucosa,
        "HbA1c": hba1c,
        "TSH": tsh,
        "T4": t4,
        "insulina": insulina,
        "diagnostico": diagnostico
    })
    st.success("Paciente agregado correctamente")

# Si hay pacientes, mostrarlos
if st.session_state.pacientes:
    st.subheader("📁 Pacientes ingresados")
    df = pd.DataFrame(st.session_state.pacientes)
    st.dataframe(df)

    # Generar análisis
    if st.button("Generar análisis e interpretación"):
        estadisticas, conteo = generar_estadisticas_endocrinas(df)

        st.subheader("📊 Estadísticas Clínicas")
        st.write(estadisticas)

        st.subheader("🧪 Casos por diagnóstico")
        st.write(conteo)

        # Gráficos
        if "glucosa" in df.columns:
            fig, ax = plt.subplots()
            ax.hist(df["glucosa"])
            ax.set_title("Distribución de Glucosa")
            st.pyplot(fig)

        if "TSH" in df.columns:
            fig, ax = plt.subplots()
            ax.hist(df["TSH"])
            ax.set_title("Distribución de TSH")
            st.pyplot(fig)

        # IA
        st.subheader("🧠 Interpretación por IA")
        interpretacion = interpretar_con_ia(estadisticas, conteo)
        st.write(interpretacion)
