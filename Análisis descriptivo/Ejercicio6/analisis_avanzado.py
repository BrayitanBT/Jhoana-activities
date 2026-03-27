import pandas as pd
import plotly.express as px
import os
import dash
from dash import html, dcc, Input, Output, dash_table

# =========================
# CARGAR DATOS
# =========================
ruta = os.path.join(os.path.dirname(__file__),'dataset_limpio_notas_estudiantes.xlsx')
dataset_limpio = pd.read_excel(ruta)

# =========================
# INICIAR APP
# =========================
app = dash.Dash(__name__)

app.layout=html.Div([
    html.H1('TABLERO AVANZADO', style={'textAlign':'center', 'backgroundColor':'#1E1BD2', 'color':'white', 'padding':'20px'}),

    #--------------------
    #Filtros del dasboard
    #-------------------
    html.Div([
        html.Label("Seleccionar carrerita"),
        dcc.Dropdown(id="filtro_carrera",
                     options=[{"label":ca,"value":ca}for ca in sorted(dataset_limpio["Carrera"].unique())],
                     value=dataset_limpio["Carrera"].unique()[0]),
        html.Br(),
        
        html.Label("rangito de edad"),
        dcc.RangeSlider(id="slider_edad",
        min = dataset_limpio["Edad"].min(),
        max = dataset_limpio["Edad"].max(),
        step = 1,
        value = [dataset_limpio["Edad"].min(), dataset_limpio["Edad"].max()],
        tooltip={"placement":"bottom","always_visible":True}
        ),
        html.Br(),
        html.Label('Rango_promedio'),
        dcc.RangeSlider(id='slider_promedio',
                        min=0,
                        max=5,
                        step=1.5,
                        value=[0,5],
                        tooltip={"placement":"bottom","always_visible":True}
                        )
    ], style={'width':'80%', 'margin':'auto'}),
    html.Br(),

    #-------------------
    #Crear Kpis
    #-------------------
    html.Div(id='kpis',
             style={'display':'flex', 'justifyContent':'space-around'}),
              html.Br(),

    #-------------------
    #Crear una tabla
    #-------------------
    dcc.Loading(dash_table.DataTable(id='tabla',
                                     page_size=8,
                                     filter_action='native',
                                     sort_action='native',
                                     row_selectable='multi',
                                     selected_rows=[],
                                     style_table={'overflowX':'auto'},
                                     style_cell={'textAlign':'center'}
                                    ),
                type='circle',
               ),
               html.Br(),

    #-------------------
    #Crear el gráfico interactivo
    #-------------------
    dcc.Loading(
        dcc.Graph(id='gra_detallado'),
        type='default'
    ),
    html.Br(),

    #-------------------
    #Crear los tabs
    #-------------------
    dcc.Tabs([
        dcc.Tab(label='Histograma', children=[dcc.Graph(id='histograma')]),
        dcc.Tab(label='Dispersión', children=[dcc.Graph(id='Dispersion')]),
        dcc.Tab(label='Desempeño', children=[dcc.Graph(id='pie')])
    ])


])

# =====================================================
# ACTUALIZACIÓN DE LA TABLA Y EL GRÁFICO GENERAL
# =====================================================

@app.callback(
    Output('tabla','data'),
    Output('tabla','columns'),
    Output('kpis','children'),
    Output('histograma','figure'),
    Output('Dispersion','figure'),
    Output('pie','figure'),
    Input('filtro_carrera','value'),
    Input('slider_edad','value'),
    Input('slider_promedio','value')
)

def actualizar_comp(carrera, rango_edad, rango_promedio):

    filtro = dataset_limpio[
        (dataset_limpio['Carrera'] == carrera) &
        (dataset_limpio['Edad'] >= rango_edad[0]) &
        (dataset_limpio['Edad'] <= rango_edad[1]) &
        (dataset_limpio['Promedio'] >= rango_promedio[0]) &
        (dataset_limpio['Promedio'] <= rango_promedio[1])
    ].copy()

    # =========================
    # KPIs
    # =========================
    promedio = round(filtro['Promedio'].mean(),2) if len(filtro)>0 else 0
    total = len(filtro)
    maximo = round(filtro['Promedio'].max(),2) if len(filtro)>0 else 0

    kpis = [
        html.Div([html.H4('Promedio'), html.H2(promedio)],
                 style={'backgroundColor':'#3498db','color':'white','padding':'15px','borderRadius':'10px'}),

        html.Div([html.H4('Total estudiantes'), html.H2(total)],
                 style={'backgroundColor':'#2ecc71','color':'white','padding':'15px','borderRadius':'10px'}),

        html.Div([html.H4('Máximo'), html.H2(maximo)],
                 style={'backgroundColor':'#e74c3c','color':'white','padding':'15px','borderRadius':'10px'})
    ]

    # =========================
    # HISTOGRAMA - Promedios
    # =========================
    fig_hist = px.histogram(
        filtro,
        x='Promedio',
        nbins=10,
        title='Histograma de Promedios',
        color_discrete_sequence=['#3498db']
    )

    # =========================
    # DISPERSIÓN - Distribución Promedios
    # =========================
    fig_disp = px.scatter(
        filtro,
        x='Promedio',
        y='Edad',
        color='Promedio',
        size='Promedio',
        title='Distribución de Promedios',
        color_continuous_scale='viridis'
    )

    # =========================
    # PIE - Edad vs Promedio
    # =========================
    edad_prom = filtro.groupby('Edad')['Promedio'].mean().reset_index()

    fig_pie = px.pie(
        edad_prom,
        values='Promedio',
        names='Edad',
        title='Edad vs Promedio (Promedio por Edad)'
    )

    # =========================
    # BARRAS - Desempeño por Carrera
    # =========================
    filtro['Desempeño'] = pd.cut(
        filtro['Promedio'],
        bins=[0,3,4,5],
        labels=['Bajo','Medio','Alto']
    )

    desempeño_carrera = filtro.groupby(['Carrera','Desempeño']).size().reset_index(name='Cantidad')

    fig_bar = px.bar(
        desempeño_carrera,
        x='Carrera',
        y='Cantidad',
        color='Desempeño',
        barmode='group',
        title='Distribución por Desempeño - Carrera'
    )

    return (
        filtro.to_dict('records'),
        [{'name':i,'id':i} for i in filtro.columns],
        kpis,
        fig_hist,
        fig_disp,
        fig_pie
    )
@app.callback(
    Output('gra_detallado', 'figure'),
    Input('tabla', 'derived_virtual_data'),
    Input('tabla', 'derived_virtual_selected_rows'))

def actualizar_tabla(rows, selected_rows):
    if rows is None:
        return px.scatter(title='Sin datos')
    dff = pd.DataFrame(rows)

    if selected_rows:
        dff = dff.iloc[selected_rows]
        fig = px.scatter(dff, x='Edad', y='Promedio', color='Desempeño', size='Promedio', title='Análisis detallado (Seleccione filas de la tabla)', trendline='ols')  
    
        return fig 
    
# =========================
# EJECUTAR
# =========================
if __name__ == "__main__":
    app.run(debug=True)


   