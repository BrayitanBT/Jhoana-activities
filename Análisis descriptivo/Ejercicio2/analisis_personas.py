import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import matplotlib.pyplot as plt

#Funciones del reporte

def cargar_datos(ruta):
    df = pd.read_csv(ruta)
    return df

def explorar_datos(df):
    print(f'\n Primeras filas \n {df.head()}')
    """ print(f'\n Informacion del DataFrame {df.info()}') """
    print('\n Información del DataFrame')
    print(df.info())
    print(f'\n Estadistica descriptiva {df.describe()}')


def salario_genero(df):
    Promedio = df.groupby('gender')['salary'].mean()
    return Promedio 

def salario_mayor_genero(prom):
    return prom.idxmax(),prom.max()

def promedios(df):
    PromedioEdades = df['age'].mean()
    PromedioSalarios = df['salary'].mean()
    MediaSalarios = df['salary'].median()
    DiferenciaSalarios = df['salary'].std()
    return PromedioEdades, PromedioSalarios, MediaSalarios, DiferenciaSalarios

def rangos_edad(df):
    bins = [18, 30, 40, 50, 60, 100]
    labels = ['18-30', '31-40', '41-50', '51-60', '60+']
    df['rango_edad'] = pd.cut(df['age'], bins = bins, labels = labels)
    df.groupby('rango_edad')['salary'].mean()
    Promedio_rango_edad = df.groupby('rango_edad')['salary'].mean()
    return Promedio_rango_edad

def probabilidad_salario(df, valor):
    probabilidad = (df['salary'] > valor).mean() * 100
    return probabilidad

def clasificacion_nivel_ingresos(df):
    bins = [0, 6000, 8000, float('inf')]
    labels = ['Bajo', 'Medio', 'Alto']
    df['nivel_ingreso'] = pd.cut(df['salary'], bins=bins, labels=labels)
    return df.groupby('nivel_ingreso')['salary'].mean()

#Funciones del pdf

def generar_pdf(dataf, nombre_pdf):
    #Crear documento
    documento = SimpleDocTemplate(nombre_pdf)
    estilos = getSampleStyleSheet()

    estilo_personalizado = ParagraphStyle('miEstilo', parent = estilos['Normal'], fontName='Helvetica', fontSize = 14, textColor = colors.blue, spaceAfter = 10)

    elementos_documento = []
    elementos_documento.append(Paragraph('REPORTE DE ANÁLISIS DE SALARIO', estilo_personalizado))
    elementos_documento.append(Spacer(1,20))
    elementos_documento.append(Image("Grafico_genero.png",width = 400, height = 250))
    elementos_documento.append(Spacer(1,20))
    elementos_documento.append(Image("grafico_rango_edad.png",width = 400, height = 250))
    elementos_documento.append(Spacer(1,20))
    elementos_documento.append(Image("histograma_salarios.png",width = 400, height = 250))

     
    data = [dataf.columns.tolist()] + dataf.values.tolist()
    tabla = Table(data)
    elementos_documento.append(tabla)
    documento.build(elementos_documento)
    print(f'PDF: "{nombre_pdf}" - Documento generado \n')

def grafico_salario_por_genero(promedio):
    plt.figure()

    #Crear una lista de colores de acuerdo al genero
    colores = []
    for genero in promedio.index:
        if genero == "Female":
            colores.append("pink")
        elif genero == "Male":
            colores.append(("blue"))
        else:
            colores.append("gray")
    promedio.plot(kind="bar", color = colores)
    plt.title("Salario Promedio por genero")
    plt.xlabel("Genero")
    plt.ylabel("Salario Promedio")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("Grafico_genero.png")
    plt.close()

def grafico_rango_salarial(rangos):
    plt.figure()
    colores = ["green", "orange", "purple", "red", "blue"]
    rangos.plot(kind="barh", color=colores)
    plt.title("Salario promedio por rango de edad")
    plt.xlabel("Salario promedio")
    plt.ylabel("Rango de edad")
    plt.tight_layout()
    plt.savefig("Grafico_rango_edad.png")
    plt.close()

def grafico_distribucion_salarios(df):
    plt.figure(figsize=(8,6))
    
    plt.hist(df['salary'], bins=10, color='skyblue', edgecolor='black')
    
    plt.title("Distribución de los salarios")
    plt.xlabel("Salario")
    plt.ylabel("Frecuencia")
    
    plt.tight_layout()
    plt.savefig("Histograma_salarios.png")
    plt.close()


#Funciones principales
def main():
    df = cargar_datos("data.csv")
    explorar_datos(df)
    Prome = salario_genero(df)

    grafico_salario_por_genero(Prome)
    
    genero, salario = salario_mayor_genero(Prome) 
    PromedioEdades, PromedioSalarios, MediaSalarios, DiferenciaSalarios = promedios(df)
    dt = rangos_edad(df)
    nivel_ingresos = clasificacion_nivel_ingresos(df)

    grafico_rango_salarial(dt)
    grafico_distribucion_salarios(df)


    print(f'Salario promedio por genero: {Prome.round(0).astype(int)}\n')
    print(f'Genero con mayor salario: {genero} - ${salario:.2f}\n ')
    print(f'Edad promedio: {PromedioEdades}\n ')
    print(f'Salario promedio: {round(PromedioSalarios,2)}\n ')
    print(f'Media del salario: {round(MediaSalarios, 2)}\n ')
    print(f'Diferencia de salario: {round(DiferenciaSalarios, 2)}\n ')
    print(dt,'\n')
    print(f'Salario promedio por rango de edad: {dt.round(2)}\n ')
    print(f'Probabilidad de un salario > 8000 = {probabilidad_salario(df,8000):.2f}\n ')
    print(f'Nivel de ingresos con base en el salario: {nivel_ingresos}\n  ')
    print('|| Tabla de ingresos ||')
    print(df,'\n')
    df.to_csv("Analisis.csv")
    print("Archivo CSV generado \n")

    Resultado_analisis=pd.DataFrame({
        'Indicador':[''
            'Salario promedio femenino:',
            'Salario promedio masculino',
            'Genero con mayor salario:',
            'Edad promedio:', 
            'Salario promedio',
            'Media salario',
            'Diferencia de salario',
            'Salario promedio por rango de edad',
            'Probabilidad de salario > 8000',
            'Nivel de clasificacion con base en el salario'  
        ],
        'Resultado':[
            Prome.get('Female', 0),
            Prome.get('Male', 0),
            genero,
            round(PromedioEdades, 2),
            PromedioSalarios,
            round(MediaSalarios, 2),
            round(DiferenciaSalarios, 2),
            round(dt, 2),
            probabilidad_salario(df,8000),
            nivel_ingresos
        ],

    })
    
    Resultado_analisis.to_csv("Analisis_salarios.csv", index = False)
    print("Reporte CSV generado \n")
    generar_pdf(Resultado_analisis, 'Análisis de salarios.pdf')  

main()


