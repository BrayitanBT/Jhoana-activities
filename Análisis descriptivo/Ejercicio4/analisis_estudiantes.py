import pandas as pd
import plotly.express as px
import os
import dash
from dash import html, Input, Output, dcc

#Cargar datos
ruta = os.path.join(os.path.dirname(__file__),'dataset_limpio_notas_estudiantes.xlsx')
dataset_limpio = pd.read_excel(ruta)


#Iniciar app
app_notas = dash.Dash(__name__)

#Crear tablero
app_notas.layout = html.Div([
                    html.H1('Tablero de notas - estudiantes', style={'textAlign':'center', 'color':"#FFFFFF", 'padding':'20px', 'fontFamily':'Arial', 'backgroundColor':"#DB8976"}),
                    html.Label('Seleccionar materia', style={'margin':'10px'}),
                    dcc.Dropdown(id='filtro_materia',
                                options=[{'label':Carrera, 'value':Carrera} for Carrera in sorted(dataset_limpio['Carrera'].unique())],
                                value=dataset_limpio['Carrera'].unique()[0],
                                style={'width':'100%','margin':'auto'}
                                ),
                    html.Br(),

                    #Crear tablas para los gráficos
                    dcc.Tabs([
                        dcc.Tab(label='Grafico de promedio', children=[dcc.Graph(id='histograma'), dcc.Graph(id = 'dispersion'), dcc.Graph(id='pie'),
                        dcc.Graph(id='barra')]),
                    ], style={'fontWeight': 'bold', 'color': '#07701780'})

])
#Callback para actualizar el gráfico
@app_notas.callback(Output('histograma', 'figure'),
                    Output("dispersion", "figure"),
                    Output('pie', 'figure'),
                    Output('barra', 'figure'),
                    Input('filtro_materia', 'value' )
                )

#Funcion para crear el gráfico
def actualizar_grafico(filtro_materia):
    filtro = dataset_limpio[dataset_limpio['Carrera']== filtro_materia]

    #crear gráficos
    grafico_histograma = px.histogram(filtro, x='Promedio', nbins=10, title=f'Distribución de promedios - {filtro_materia}', color_discrete_sequence=["#E61A1A"]).update_layout(template='plotly_white', yaxis_title='Cantidad de estudiantes') 

    #Personalizar el diseño
    grafico_histograma.update_layout(
        template="plotly_white",
        yaxis_title="Cantidad de estudiantes"
    )
    grafico_disper = px.scatter(
        filtro,
        x="Edad",
        y="Promedio",
        title=f"edad vs promedio - {filtro_materia}",
        color_discrete_sequence=["#e74c3c"]
    )
    grafico_pie = px.pie(filtro, names='Desempeño', title=f'Desempeño - {filtro_materia}')
    promedios = filtro.groupby('Carrera')['Promedio'].mean().reset_index()
    grafico_barra = px.bar(promedios, x="Carrera", y="Promedio", title=f"Promedio por carrera - {filtro_materia}", color_discrete_sequence=["#ff9f22"]) 
    return grafico_histograma, grafico_disper, grafico_pie, grafico_barra


#Ejecutar app
if __name__ == '__main__':
    app_notas.run(debug=True)
