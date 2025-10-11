# get_data.py
# ------------------------------------------
# Propósito: descargar y cargar los datos iniciales
# 1. Obtener polígonos de barrios o zonas de La Plata desde OSM
# 2. Obtener ubicación de cervecerías, bares y pubs desde OSM

import osmnx as ox
import geopandas as gpd
import pandas as pd

ciudad = "La Plata, Argentina"

# --------------------------------
# 1. Descargar los polígonos de barrios o zonas
# --------------------------------
tags_barrios = {
    "boundary": "administrative",
    "admin_level": ["9", "10"],  # niveles más bajos suelen ser barrios
    "place": ["suburb", "neighbourhood"]
}

barrios = ox.features_from_place(ciudad, tags_barrios)
barrios = barrios.to_crs(epsg=4326)
barrios.to_file("data/raw/barrios_la_plata.geojson", driver="GeoJSON")
print("Barrios guardados en data/raw/barrios_la_plata.geojson")

# --------------------------------
# 2. Descargar ubicación de cervecerías
# --------------------------------
tags_cervecerias = {
    "amenity": ["bar", "pub", "restaurant"],
    "craft": ["brewery", "microbrewery"],
    "brewery": "yes"
}

cervecerias = ox.features_from_place(ciudad, tags_cervecerias)

# Filtrar por nombre (para encontrar lugares con 'cervecería', 'beer', etc.)
cervecerias = cervecerias[
    cervecerias["name"].str.contains("cervec", case=False, na=False)
    | cervecerias["name"].str.contains("beer", case=False, na=False)
    | cervecerias["name"].str.contains("brew", case=False, na=False)
    | cervecerias["name"].str.contains("malta", case=False, na=False)
]

# Cargar cervecerías desde tu archivo Excel
google_cervecerias = pd.read_excel("data/cervecerias.xlsx")

# Convertir geometrías no puntuales a centroides
cervecerias["geometry"] = cervecerias.geometry.apply(
    lambda geom: geom.centroid if geom.type != "Point" else geom
)

cervecerias = cervecerias.to_crs(epsg=4326)
cervecerias.to_file("data/raw/cervecerias_la_plata.geojson", driver="GeoJSON")
print("Cervecerías guardadas en data/raw/cervecerias_la_plata.geojson")

print(f"Se encontraron {len(cervecerias)} cervecerías aproximadamente.")
