import streamlit as st

st.set_page_config(page_title="Calculadora de Vitrales", page_icon="🪟")

st.title("Calculadora de Vitrales")

st.write("Ingrese las medidas aproximadas del vitral para calcular el costo estimado.")

pulgadas_por_pie = 144
precio_por_pie = 90

ancho = st.number_input("Ancho en pulgadas:", min_value=0.0, step=1.0)
largo = st.number_input("Largo en pulgadas:", min_value=0.0, step=1.0)

if ancho > 0 and largo > 0:
    pies_totales = (ancho * largo) / pulgadas_por_pie
    costo = pies_totales * precio_por_pie

    st.subheader("Resultado")
    st.write(f"Pies cuadrados: **{pies_totales:.2f}**")
    st.write(f"Costo estimado: **${costo:,.2f} DLLS**")

    st.caption("Este cálculo es aproximado y puede variar según diseño, tipo de vidrio e instalación.")
else:
    st.info("Ingrese el ancho y largo para calcular el costo.")
