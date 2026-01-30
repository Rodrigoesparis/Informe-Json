import pandas as pd
import webbrowser
from pathlib import Path

# 1) Ruta del JSON
FICHERO_JSON = "C:\\Users\\rodri\\Desktop\\Clase\\2_Curso\\Desarrollo interfaces\\Pandas\\InformesJson\\Json.json"
df = pd.read_json(FICHERO_JSON)

# 3) Mostrar por consola (para comprobar)
print("=== DATAFRAME CARGADO DESDE JSON ===")
print(df)

# 4) Generar HTML bonito (tabla)
html = df.to_html(index=False)

# 5) Guardar el informe HTML
salida = Path("informe_json.html")
salida.write_text(html, encoding="utf-8")
print(f"\n✅ Informe guardado en: {salida.resolve()}")


#--EJERCICIOS--
#Ejercicio 1
df_por_anio = df.sort_values(by="anio")

print("Por año")
print(df_por_anio)

#Ejercicio 2
df_desde_2010 = df[df["anio"] >= 2010]

print("Desde 2010")
print(df_desde_2010)

#Ejercicio 3

df_con_media = df.copy() #Copia el dataframe original para no modificar el original(Asi no cambiamos nada importante)
df_con_media["duracion_media_cancion"] = (#Añade una nueva columna con la media de duracion por cancion
    df_con_media["duracion_min"] / df_con_media["canciones"] #Realiza el calculo con la duracion en min entre las canciones
)

print("Duracion media")
print(df_con_media)


#Ejercicio 4
print("Resumen") #Algunos datos que podrian ser relevantes

print(f"Número total de álbumes: {len(df)}") #Numero de elementos
print(f"Año más antiguo: {df['anio'].min()}") #Saca el minimo
print(f"Año más reciente: {df['anio'].max()}") #Saca el maximo Dabarca

print(f"Duración media de los álbumes: {df['duracion_min'].mean():.2f} minutos")#Mismo calculo de antes pero ahora con albumes
print(f"Número medio de canciones por álbum: {df['canciones'].mean():.2f}")#Otro calculo de una media

#Abrir en el navegador
webbrowser.open(salida.resolve().as_uri())
