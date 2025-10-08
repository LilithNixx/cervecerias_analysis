#get_data.py
# ------------------------------------------
#Propósito: descargar y cargar los datos iniciales
# 1. Obtener los polígonos de barrios de La Plata desde OSM.
# 2. Obtener la ubicación de las cervecerías desde OSM

import osmnx as ox
import geopandas as gpd

ciudad = "La Plata, Argentina"

#--------------------------------
# 1. Descargar los polígonos de barrios
#--------------------------------
barrios = ox.geocode_to_gdf(ciudad)
barrios = barrios.to_crs(epsg=4326)
barrios.to_file("data/raw/barrios_la_plata.geojson", driver="GeoJSON")
print("Barrios guardados en data/raw/barrios_la_plata.geojson")

#--------------------------------
#2. Descargar la ubicación de las cervecerías
#--------------------------------
tags = {"amenity": "pub"}
cervecerias = ox.features_from_place(ciudad, tags)

#Convertir geometrías que no sean Point a su centroide
cervecerias["geometry"] = cervecerias.geometry.apply(
    lambda geom: geom.centroid if geom.type != "Point" else geom
)

# Todas las cervecerías tienen Point geometry
cervecerias.to_file("data/raw/cervecerias_la_plata.geojson", driver="GeoJSON")
print("Cercevecerias guardadas en data/raw/cervecerias_la_plata.geojson")

