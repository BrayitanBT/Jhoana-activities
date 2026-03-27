from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


import pandas as pd
import plotly.express as pw
#cargar los datos
flo = pd.read_csv("Iris_con_datos_incorrectos.csv")

print(flo)
print(flo.describe())

#Mostrar cuantas clases de especies tiene el dataset
print(flo['Species'].value_counts())
print(flo['Species'].value_counts(normalize=True)*100)

graf = pw.bar(flo, x='PetalLengthCm', y='PetalWidthCm', color = 'Species', title = 'Relación entre largo y ancho del petalo')
graf.show()

#creación del modelo de clasificación
# x = datos de entrada, y = los datos que devuelve (lo que desea predecir)

x = flo.drop('Species', axis = 1)
y = flo['Species']

#dividir los datos de acuerdo a las variables

X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2)

#Arbol del modelo

arbol = DecisionTreeClassifier()
arbol.fit(X_train, y_train)

#predecir nuevas especies
pred = arbol.predict(X_test)

print(pred)
print('Exactitud', accuracy_score(y_test, pred))
