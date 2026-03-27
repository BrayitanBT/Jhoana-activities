import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import matplotlib.pyplot as plt

# ----- Dataframe -----
def cargar_datos(ruta):
    df = pd.read_csv(ruta)
    return df

# ----- Carga y análisis de archivos del dataset -----
def explorar_datos(df):
    print("\nPrimeras 5 filas:")
    print(df.head())

    print("\nInformación general:")
    print(df.info())

    print("\nEstadísticas descriptivas:")
    print(df.describe())

    print("\nCantidad de registros:", df.shape[0])
    print("Cantidad de columnas:", df.shape[1])
    print("\nValores nulos por columna:")
    print(df.isnull().sum())

# ----- Funciones del reporte -----
    
# ----- Limpieza del dataset -----
def limpiar_datos(df):
    df = df.drop_duplicates()
    df = df.fillna({'Oro':0,'Plata':0,'Bronce':0})
    return df

# ----- Análisis estadístico -----
def analisis_estadistico(df):
    
    df['Total_medallas'] = df['Oro'] + df['Plata'] + df['Bronce']
    
    pais_mas_oro = df[df['Oro']==df['Oro'].max()]
    pais_mas_total = df.loc[df['Total_medallas'].idxmax(), 'Pais']
    
    promedio = df['Total_medallas'].mean()
    mediana = df['Total_medallas'].median()
    desviacion = df['Total_medallas'].std()
    
    return df, pais_mas_oro, pais_mas_total, promedio, mediana, desviacion

def calcular_probabilidades(df):
    
    prob_10 = (df['Total_medallas'] > 10).mean() * 100
    prob_oro_5 = (df['Oro'] > 5).mean() * 100
    prob_una = (df['Total_medallas'] >= 1).mean() * 100
    
    return prob_10, prob_oro_5, prob_una

def ranking_paises(df):
    
    ranking = df.sort_values(by='Total_medallas', ascending=False)
    
    top5 = ranking.head(5)
    top5_oro = df.sort_values(by='Oro', ascending=False).head(5)
    
    pais_menos = df.loc[df['Total_medallas'].idxmin(), 'Pais']
    
    return ranking, top5, top5_oro, pais_menos

# ----- Gráficos estadísticos -----
def grafico_top10(df):
    top10 = df.sort_values(by='Total_medallas', ascending=False).head(10)
    plt.figure(figsize=(10,6))
    plt.bar(top10['Pais'], top10['Total_medallas'], color='blue')
    plt.xticks(rotation=45)
    plt.title("Top 10 países por total de medallas")
    plt.tight_layout()
    plt.savefig("top10_medallas.png")
    plt.close()

def grafico_oro(df):
    plt.figure(figsize=(10,6))
    plt.bar(df['Pais'], df['Oro'], color='gold')
    plt.xticks(rotation=90)
    plt.title("Medallas de oro por país")
    plt.tight_layout()
    plt.savefig("oro_por_pais.png")
    plt.close()

def histograma_medallas(df):
    plt.figure(figsize=(8,6))
    plt.hist(df['Total_medallas'], bins=10, edgecolor='black')
    plt.title("Distribución total de medallas")
    plt.tight_layout()
    plt.savefig("histograma_medallas.png")
    plt.close()

def boxplot_medallas(df):
    plt.figure(figsize=(6,6))
    plt.boxplot(df['Total_medallas'])
    plt.title("Boxplot total de medallas")
    plt.tight_layout()
    plt.savefig("boxplot_medallas.png")
    plt.close()

# ----- Nivel de rendimiento -----
def nivel_rendimiento(df):
    bins = [0, 10, 20, float('inf')]
    labels = ['Bajo', 'Medio', 'Alto']
    df['Nivel_rendimiento'] = pd.cut(df['Total_medallas'], bins=bins, labels=labels)
    return df

# ----- Reporte en PDF -----
def generar_pdf(df, pais_mas_oro, pais_mas_total, promedio, mediana, desviacion):

    documento = SimpleDocTemplate("Reporte_medallas.pdf")
    estilos = getSampleStyleSheet()
    elementos = []

    # Título
    elementos.append(Paragraph("REPORTE ANÁLISIS DE MEDALLAS",
                               estilos['Title']))
    elementos.append(Spacer(1,20))

    # Tabla resumen
    data_tabla = [
        ['Indicador', 'Resultado'],
        ['País con más medallas de oro', pais_mas_oro['Pais'].values[0]],
        ['País con más medallas totales', pais_mas_total],
        ['Promedio de medallas totales', round(promedio,2)],
        ['Mediana de medallas totales', mediana],
        ['Desviación estándar', round(desviacion,2)]
    ]

    tabla = Table(data_tabla, colWidths=[250, 250])
    tabla.setStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.lightblue),
        ('TEXTCOLOR', (0,0), (-1,0), colors.black),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 12),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
    ])

    elementos.append(tabla)
    elementos.append(Spacer(1,20))

    # Gráficos
    elementos.append(Paragraph("1. Top 10 Países por Medallas",
                               estilos['Heading2']))
    elementos.append(Spacer(1,10))
    elementos.append(Image("top10_medallas.png",
                           width=450, height=300))
    elementos.append(Spacer(1,20))

    elementos.append(Paragraph("2. Medallas de Oro por País",
                               estilos['Heading2']))
    elementos.append(Spacer(1,10))
    elementos.append(Image("oro_por_pais.png",
                           width=450, height=300))
    elementos.append(Spacer(1,20))

    elementos.append(Paragraph("3. Distribución Total de Medallas",
                               estilos['Heading2']))
    elementos.append(Spacer(1,10))
    elementos.append(Image("histograma_medallas.png",
                           width=450, height=300))
    elementos.append(Spacer(1,20))

    elementos.append(Paragraph("4. Boxplot Comparativo",
                               estilos['Heading2']))
    elementos.append(Spacer(1,10))
    elementos.append(Image("boxplot_medallas.png",
                           width=400, height=300))
    elementos.append(Spacer(1,20))

    # Conclusión
    elementos.append(Paragraph(
        "Conclusión: El análisis evidencia que pocos países concentran "
        "la mayoría de las medallas. La distribución muestra asimetría, "
        "indicando desigualdad competitiva. El ranking permite identificar "
        "claramente los líderes deportivos y las diferencias entre países.",
        estilos['Normal']
    ))

    documento.build(elementos)
    print("PDF generado correctamente.")


# ----- Funciones principales -----
def main():
    df = cargar_datos("medallas.csv")
    explorar_datos(df)

    df = limpiar_datos(df)

    df, pais_mas_oro, pais_mas_total, promedio, mediana, desviacion = analisis_estadistico(df)

    prob_10, prob_oro_5, prob_una = calcular_probabilidades(df)

    ranking, top5, top5_oro, pais_menos = ranking_paises(df)

    df = nivel_rendimiento(df)

    print("\nPaís con más oro:", pais_mas_oro)
    print("País con más medallas:", pais_mas_total)
    print("Promedio:", promedio)
    print("Mediana:", mediana)
    print("Desviación estándar:", desviacion)

    print("\nProbabilidad >10 medallas:", prob_10)
    print("Probabilidad >5 oro:", prob_oro_5)
    print("Probabilidad al menos 1 medalla:", prob_una)

    print("\nTop 5 total:\n", top5)
    print("\nTop 5 oro:\n", top5_oro)
    print("\nPaís con menos medallas:", pais_menos)

    print("\nNivel de rendimiento:\n", df['Nivel_rendimiento'].value_counts())

    # Gráficos
    grafico_top10(df)
    grafico_oro(df)
    histograma_medallas(df)
    boxplot_medallas(df)

    # Exportar Excel
    df.to_excel("Reporte_medallas.xlsx", index=False)

    # PDF
    generar_pdf(df, pais_mas_oro, pais_mas_total, promedio, mediana, desviacion)


main()