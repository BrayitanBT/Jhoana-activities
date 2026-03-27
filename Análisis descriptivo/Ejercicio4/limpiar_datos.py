import pandas as pd
from unidecode import unidecode
import os

#Cargar datos
ruta = os.path.join(os.path.dirname(__file__),'notas_estudiantes.csv')
dataset = pd.read_csv(ruta)
print(dataset)

#Limpiar los espacios en blanco, cambiar primera letra por una mayuscula, quitar tildes (Carrera)

dataset['Carrera'] = dataset['Carrera'].apply(lambda x: unidecode(x.strip().title()) if isinstance(x, str) else x)


#Limpiar los espacios en blanco, cambiar primera letra por una mayuscula, quitar tildes (Nombre)
dataset['Nombre'] = dataset['Nombre'].apply(lambda x: unidecode(x.strip().title()) if isinstance(x, str) else x)


#Eliminar filas con nombres, edad, carrera y notas que están vacíos
dataset = dataset.dropna(subset=['Nombre', 'Edad', 'Carrera', 'Nota1', 'Nota2', 'Nota3'])


#Cambiar tipo de dato float a int
dataset['Edad'] = dataset['Edad'].astype(int)


#Eliminar duplicados
dataset = dataset.drop_duplicates()

#Crear función para calcular el promedio de la materia
dataset ['Promedio'] = dataset[['Nota1', 'Nota2', 'Nota3',]].mean(axis=1)
dataset ['Promedio'] = dataset['Promedio'].round(1)

#Crear función para clasificar promedio en excelente, bueno y regular
def clasificar_promedio(prome):
    if prome >= 4.5:
        return 'Excelente'
    elif prome >= 3.5:
        return 'Bueno'
    elif prome >= 2.5:
        return 'Regular'
    else:
        return 'Deficiente'

#Llamar la función y crear columna desempeño
dataset['Desempeño'] = dataset['Promedio'].apply(clasificar_promedio)
print(dataset)

#Exportar a excel
nuevo_dataset = dataset.to_excel('dataset_limpio_notas_estudiantes.xlsx', index=False)
print('Archivo xlsx generado')