import pandas as pd

#Leer un archivo

df = pd.read_excel("estudiantes.xlsx")
""" print (df)

print(df.head) #Aquí me muestra las primeras 5 filas
print(df.info()) #Aquí se muestra la información general (Cómo están distribuidas, tipos de datos, memoria al visualizar, etc) """


df["promedio"]=df[["matematica","ingles", "ciencias"]].mean(axis=1)
print(df)   #agregar una fila que me calcule el promedio

df["estado"]= df["promedio"].apply(

    lambda x:"Accede a la beca" if x >= 4.5 else "No accede a la beca"
)
print(df.isnull().sum())
print (df)


#guardarla en un nuevo archivo excel
df.to_excel("analisis_resultados.xlsx",index=False)
print("Archivo de excel generado")