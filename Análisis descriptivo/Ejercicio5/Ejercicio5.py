import pandas as pd
import plotly.express as px
import dash
from dash import html, dcc, Input, Output

# =========================
# CARGAR Y PREPARAR DATOS
# =========================

df = pd.read_excel("Reporte_medallas.xlsx")

""" # Limpieza
df = df.drop_duplicates()
df = df.fillna({'Oro':0,'Plata':0,'Bronce':0})

# Crear total de medallas
df['Total_medallas'] = df['Oro'] + df['Plata'] + df['Bronce']

# Nivel de rendimiento
bins = [0, 10, 20, float('inf')]
labels = ['Bajo', 'Medio', 'Alto']
df['Nivel_rendimiento'] = pd.cut(df['Total_medallas'], bins=bins, labels=labels) """

# =========================
# INICIAR APP
# =========================

app = dash.Dash(__name__)

# =========================
# LAYOUT
# =========================

app.layout = html.Div([

    # TÍTULO
    html.H1("🏅 Análisis de Medallas",
            style={
                "textAlign": "center",
                "backgroundColor": "#4a76e6",
                "color": "white",
                "padding": "20px"
            }),

    # FILTROS
    html.Div([
        html.Div([
            html.Label("Seleccionar tipo de gráfico"),
            dcc.Dropdown(
                id="tipo_grafico",
                options=[
                    {"label":"Top 10 Países","value":"top10"},
                    {"label":"Medallas de Oro","value":"oro"},
                    {"label":"Histograma","value":"histograma"},
                    {"label":"Boxplot","value":"boxplot"},
                    {"label":"Distribución Nivel Rendimiento","value":"nivel"}
                ],
                value="top10"
            )
        ], style={"width":"48%","display":"inline-block"}),

        html.Div([
            html.Label("Filtrar por país"),
            dcc.Dropdown(
                id="filtro_pais",
                options=[{"label":"Todos","value":"Todos"}] +
                        [{"label":p,"value":p} for p in sorted(df['Pais'].unique())],
                value="Todos"
            )
        ], style={"width":"48%","float":"right","display":"inline-block"})

    ], style={"padding":"20px", "gap":"15px", "display":"flex","justify-content":"center", "align-items":"center", "flex-direction":"column"}),

    # KPI
    html.Div(id="kpi_total",
             style={
                 "textAlign":"center",
                 "fontSize":"22px",
                 "fontWeight":"bold",
                 "padding":"10px"
             }),

    # GRÁFICO PRINCIPAL
    dcc.Graph(id="grafico_principal"),

    # GRÁFICO CIRCULAR
    dcc.Graph(id="grafico_pie")

], style={"backgroundColor":"#fdebd3"})


# =========================
# CALLBACK
# =========================

@app.callback(
    Output("grafico_principal","figure"),
    Output("grafico_pie","figure"),
    Output("kpi_total","children"),
    Input("tipo_grafico","value"),
    Input("filtro_pais","value")
)
def actualizar_dashboard(tipo_grafico, filtro_pais):

    # Filtrar
    if filtro_pais == "Todos":
        df_filtrado = df.copy()
    else:
        df_filtrado = df[df["Pais"] == filtro_pais]

    # KPI
    total_general = df_filtrado["Total_medallas"].sum()
    kpi_texto = f"🎯 Total General de Medallas: {total_general}"

    # =====================
    # GRÁFICOS DINÁMICOS
    # =====================

    if tipo_grafico == "top10":
        top10 = df_filtrado.sort_values(
            by="Total_medallas",
            ascending=False
        ).head(10)

        fig_principal = px.bar(
            top10,
            x="Pais",
            y="Total_medallas",
            title="Top 10 Países por Total de Medallas",
            color="Total_medallas",
            color_continuous_scale="Blues"
        )

    elif tipo_grafico == "oro":

        fig_principal = px.bar(
            df_filtrado,
            x="Pais",
            y="Oro",
            title="Medallas de Oro por País",
            color="Oro",
            color_continuous_scale="YlOrBr"
        )

    elif tipo_grafico == "histograma":

        fig_principal = px.histogram(
            df_filtrado,
            x="Total_medallas",
            nbins=10,
            title="Distribución Total de Medallas",
            color_discrete_sequence=["#e74c3c"]
        )

    elif tipo_grafico == "boxplot":

        fig_principal = px.box(
            df_filtrado,
            y="Total_medallas",
            title="Boxplot Total de Medallas",
            color_discrete_sequence=["#8e44ad"]
        )

    elif tipo_grafico == "nivel":

        conteo = df_filtrado["Nivel_rendimiento"].value_counts().reset_index()
        conteo.columns = ["Nivel","Cantidad"]

        fig_principal = px.bar(
            conteo,
            x="Nivel",
            y="Cantidad",
            title="Distribución por Nivel de Rendimiento",
            color="Nivel"
        )

    # =====================
    # GRÁFICO PIE (FIJO)
    # =====================

    pie_data = df_filtrado["Nivel_rendimiento"].value_counts().reset_index()
    pie_data.columns = ["Nivel","Cantidad"]

    fig_pie = px.pie(
        pie_data,
        names="Nivel",
        values="Cantidad",
        title="Proporción por Nivel de Rendimiento"
    )

    return fig_principal, fig_pie, kpi_texto


# =========================
# EJECUTAR
# =========================

if __name__ == "__main__":
    app.run(debug=True)