import pandas as pd
import numpy as np

#cargar datos sucios
df = pd.read_csv('ventas_sucias.csv')

print("primeras 5 filas del dataset sucio:")
print(df.head(5))

print("\nInformación del dataset sucio:")
print(df.info())

df = df.dropna(subset=["ID_Orden"])
print("\nInformación del dataset después de eliminar filas con ID_Orden nulo:")
print(df.info())

df["Precio_Unitario"] = df["Precio_Unitario"].replace('[\$,USD,usd]', '', regex=True).astype(float)
print("\nInformación del dataset después de limpiar el campo de precio:")
print(df.info())

df["Categoria"] = df["Categoria"].str.strip().str.lower().str.title()
df["Categoria"] = df["Categoria"].replace({'Electro': 'Electrónica', 'Hogar': 'Hogar', 'Muebles': 'Muebles'})   
print("\nInformación del dataset después de limpiar el campo de categoría:")        
print(df.info())

df["Cantidad"] = df["Cantidad"].apply(lambda x: x if x > 0 else np.nan)
df["Edad_Cliente"] = df["Edad_Cliente"].apply(lambda x: x if 0 < x < 120 else np.nan)
print("\nInformación del dataset después de limpiar los campos de cantidad y edad:")    
print(df.info())

df["Fecha"] = pd.to_datetime(df["Fecha"], errors='coerce', dayfirst=True)
print("\nInformación del dataset después de convertir el campo de fecha a datetime:")
print(df.info())

print("\nPrimeras 5 filas del dataset limpio:")
print(df.head(5))

df.to_csv("ventas_limpias_techelectro.csv", index=False)
print("\n¡Archivo 'ventas_limpias_techelectro.csv' generado con éxito!")