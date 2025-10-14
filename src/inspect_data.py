import geopandas as gpd
import pandas as pd

#Cargar archivos
barrios = gpd.read_file("data/raw/barrios_la_plata.geojson")
cervecerias = gpd.read_file("data/raw/cervecerias_la_plata.geojson")
google_cervecerias = pd.read_excel("data/cervecerias.xlsx")
cervecerias_combinadas = gpd.read_file("data/processed/cervecerias_combinadas.geojson")

#Mostrar info general
#print("=== Barrios de La Plata ===")
#print(barrios.info())
#print(barrios.columns)
#print(len(barrios))

#print("\n=== Cervecerías en La Plata ===")
#print(cervecerias.info())
#print(cervecerias.columns)
#print(cervecerias.head())
#print(cervecerias["name"])
#print(cervecerias.shape)
#print("OSM: ", len(cervecerias))

#print("===archivo cervecerias.xlsx ===")
#print("Google: ", len(google_cervecerias))
#print(google_cervecerias.head())
#print(google_cervecerias.columns)

#print("\n=== Cervecerías combinadas ===")
#print(google_cervecerias[['name', 'address']].duplicated().sum())
#print(cervecerias_combinadas.columns)
#print(cervecerias_combinadas.info())
#print(len(gpd.read_file(cervecerias_combinadas)))
#print(cervecerias_combinadas.head())
#print(cervecerias_combinadas.crs)
print("Total de cervecerías: ", len(cervecerias_combinadas))
print("Con geometría:", cervecerias_combinadas.geometry.notnull().sum())
print("Sin geometría:", cervecerias_combinadas.geometry.isnull().sum())

#sin_geo = cervecerias_combinadas[cervecerias_combinadas.geometry.isnull()]
#print("Cervecerías sin geometría:")
#print(sin_geo[['name', 'address']])


#pd.set_option('display.max_rows', None)
#print(google_cervecerias)
