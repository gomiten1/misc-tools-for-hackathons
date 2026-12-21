"""Dashboard rápido con Streamlit.

Solo correr:  streamlit run streamlitApp.py   (sube un CSV o usa datos de ejemplo)

Como librería, arma tu propia app con las piezas:
    import streamlit as st
    from streamlitApp import sampleData, filterSidebar, showChart
    df = filterSidebar(sampleData())
    st.dataframe(df)
    showChart(df)
"""
import numpy as np
import pandas as pd
import streamlit as st


@st.cache_data
def sampleData() -> pd.DataFrame:
    rng = np.random.default_rng(0)
    n = 500
    df = pd.DataFrame({
        "fecha": pd.date_range("2024-01-01", periods=n, freq="D"),
        "region": rng.choice(["Norte", "Sur", "Este", "Oeste"], n),
        "visitas": rng.poisson(200, n),
    })
    df["ventas"] = (df["visitas"] * rng.uniform(0.5, 1.5, n)).round(1)
    return df


def filterSidebar(df: pd.DataFrame, maxUnique: int = 30) -> pd.DataFrame:
    """Filtro en la barra lateral por una columna categórica (pocos valores únicos)."""
    cats = [c for c in df.select_dtypes(exclude=["number", "datetime"]).columns if df[c].nunique() <= maxUnique]
    if not cats:
        return df
    col = st.sidebar.selectbox("Filtrar por", cats)
    picked = st.sidebar.multiselect(col, sorted(df[col].dropna().unique()), default=None)
    return df[df[col].isin(picked)] if picked else df


def showChart(df: pd.DataFrame) -> None:
    """Selector de columna + tipo (línea, barras, histograma) y el gráfico."""
    nums = df.select_dtypes("number").columns.tolist()
    if not nums:
        st.warning("No hay columnas numéricas para graficar")
        return
    y = st.selectbox("Columna numérica", nums)
    kind = st.radio("Tipo", ["línea", "barras", "histograma"], horizontal=True)
    if kind == "histograma":
        counts = pd.cut(df[y], bins=20).value_counts().sort_index()
        counts.index = counts.index.astype(str)
        st.bar_chart(counts)
    else:
        x = st.selectbox("Eje X (opcional)", [None] + df.columns.tolist())
        data = df.set_index(x)[y] if x else df[y]
        (st.line_chart if kind == "línea" else st.bar_chart)(data)


def main() -> None:
    st.set_page_config(page_title="Dashboard", layout="wide")
    st.title("Dashboard")
    up = st.sidebar.file_uploader("Sube un CSV", type="csv")
    df = pd.read_csv(up) if up else sampleData()
    if not up:
        st.sidebar.info("Usando datos de ejemplo")
    df = filterSidebar(df)
    st.caption(f"{len(df)} filas, {df.shape[1]} columnas")
    st.dataframe(df, width="stretch")
    st.subheader("Resumen")
    st.dataframe(df.describe(include="all").T, width="stretch")
    st.subheader("Gráfico")
    showChart(df)


if __name__ == "__main__":
    main()
