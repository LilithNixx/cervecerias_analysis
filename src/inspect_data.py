import geopandas as gpd
import pandas as pd

#Cargar archivos
barrios = gpd.read_file("data/raw/barrios_la_plata.geojson")
cervecerias = gpd.read_file("data/raw/cervecerias_la_plata.geojson")
google_cervecerias = pd.read_excel("data/cervecerias.xlsx")


#Mostrar info general
#print("=== Barrios de La Plata ===")
#print(barrios.info())
print(barrios.columns)
print(len(barrios))

print("\n=== Cervecerías en La Plata ===")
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