import pandas as pd

# --- Datos ---

# Información de estudiantes
data_estudiantes = {
    'nombre': [
        'Ana', 'Luis', 'Carlos', 'María', 'Juan',
        'Sofía', 'Pedro', 'Laura', 'Miguel', 'Lucía',
        'Andrés', 'Valentina', 'Jorge', 'Camila', 'Diego',
        'Paula', 'Fernando', 'Elena', 'Ricardo', 'Natalia'
    ],
    'edad': [
        30, 25, 40, 28, 35,
        22, 45, 33, 38, 26,
        41, 24, 50, 29, 34,
        27, 48, 32, 44, 21
    ]
}

df_estudiantes = pd.DataFrame(data_estudiantes)

# Información de asistencia
data_asistencia = {
    'nombre': [
        'Ana', 'Luis', 'Carlos', 'María', 'Juan',
        'Sofía', 'Pedro', 'Laura', 'Miguel', 'Lucía',
        'Andrés', 'Valentina', 'Jorge', 'Camila', 'Diego',
        'Paula', 'Fernando', 'Elena', 'Ricardo', 'Natalia'
    ],
    'edad': [
        30, 25, 40, 28, 35,
        22, 45, 33, 38, 26,
        41, 24, 50, 29, 34,
        27, 48, 32, 44, 21
    ],
    'fecha': [
        '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05',
        '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05',
        '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05',
        '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05', '2025-10-05'
    ],
    'asistencia': [
        True, False, True, True, True,
        False, True, True, False, True,
        True, True, False, True, True,
        False, True, True, False, True
    ],
    'genero': [
        'Femenino', 'Masculino', 'Masculino', 'Femenino', 'Masculino',
        'Femenino', 'Masculino', 'Femenino', 'Masculino', 'Femenino',
        'Masculino', 'Femenino', 'Masculino', 'Femenino', 'Masculino',
        'Femenino', 'Masculino', 'Femenino', 'Masculino', 'Femenino'
    ]
}

df_asistencia = pd.DataFrame(data_asistencia)

# --- Función de reporte completo ---
def reporte_asistencia(df_asistencia):
    print("\n===== REPORTE DE ASISTENCIA =====\n")
    
    # 1️ Mostrar DataFrame completo
    print("DataFrame completo de asistencia:\n")
    print(df_asistencia)
    
    # 2️ Nombres de los que asistieron
    asistentes = df_asistencia[df_asistencia['asistencia']]['nombre'].tolist()
    print("\nNombres de los estudiantes que asistieron:")
    print(", ".join(asistentes))
    
    # 3️ Promedio de edades
    promedio_edad = int(df_asistencia['edad'].mean())
    print(f"\nPromedio de edad de los estudiantes: {promedio_edad:.2f} años")
    # 4️ Cantidad que asistió y no asistió
    asistieron = df_asistencia['asistencia'].sum()
    no_asistieron = len(df_asistencia) - asistieron
    print(f"\nCantidad que asistió: {asistieron}")
    print(f"Cantidad que no asistió: {no_asistieron}")
    
    # 5️ Asistencia por género
    conteo_genero = df_asistencia[df_asistencia['asistencia']].groupby('genero').size()
    print("\nAsistencia por género:")
    for genero, cantidad in conteo_genero.items():
        print(f"{genero}: {cantidad}")
    
    print("\n===== FIN DEL REPORTE =====")

# --- Lista de estudiantes y reporte de asistencia ---
print("\n===== Lista de estudiantes =====\n")
print(df_estudiantes)
reporte_asistencia(df_asistencia)


#guardarla en un nuevo archivo excel
df_asistencia.to_csv("reporte_asistencia.csv")
print("\nArchivo CSV generado")
