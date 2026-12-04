"""
Módulo: dashboard.py
Responsable: Integrante 5
Función: Tarjetas de indicadores clave (KPIs) y resultados en el panel central.
"""

import streamlit as st
from typing import Dict, Any


def renderizar_tarjetas_kpi(res_potencia: Dict[str, Any], veredicto: Dict[str, Any]) -> None:
    """Despliega las tarjetas principales de resultados en el panel central."""
    col1, col2, col3 = st.columns(3)
    col1.metric("Pérdida Total (Atotal)", f"{res_potencia['perdida_total_db']} dB")
    col2.metric("Potencia Recibida (Prx)", f"{res_potencia['p_rx_dbm']} dBm")
    col3.metric("Margen de Seguridad (M)", f"{res_potencia['margen_seguridad_db']} dB")

    # El estado va en una franja de ancho completo para que el texto no se corte
    if not veredicto["viable"]:
        aviso = st.error
    elif veredicto["estado"] == "CRÍTICO / EN RIESGO":
        aviso = st.warning
    else:
        aviso = st.success
    aviso(f"**Estado del Enlace:** {veredicto['estado']}")
