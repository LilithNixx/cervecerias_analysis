# src/get_data.py
# ------------------------------------------
# Propósito: descargar y cargar los datos iniciales de La Plata
# 1. Obtener polígonos de barrios o zonas
# 2. Obtener ubicación de cervecerías, bares y pubs desde OSM
# ------------------------------------------

import os
import osmnx as ox
import geopandas as gpd

def descargar_barrios(ciudad="La Plata, Argentina", 
                      output_path="data/raw/barrios_la_plata.geojson"):
    """
    Descarga los polígonos de barrios o zonas de una ciudad desde OSM.
    Convierte el CRS a EPSG:4326 y guarda un GeoJSON.
    Si el archivo ya existe, lo carga directamente.
    """
    if os.path.exists(output_path):
        print(f"📂 Barrios ya existen en {output_path}, cargando archivo...")
        return gpd.read_file(output_path)

    print("📥 Descargando barrios desde OSM...")
    
    # Definir etiquetas para barrios/suburbios/neighbourhoods
    tags_barrios = {
        "boundary": "administrative",
        "admin_level": ["9", "10"],  # niveles más bajos suelen ser barrios
        "place": ["suburb", "neighbourhood"]
    }

    # Descargar y convertir CRS
    barrios = ox.features_from_place(ciudad, tags_barrios)
    barrios = barrios.to_crs(epsg=4326)

    # Guardar GeoJSON
    barrios.to_file(output_path, driver="GeoJSON")
    print(f"✅ Barrios guardados en {output_path} ({len(barrios)} registros)")
    return barrios


def descargar_cervecerias_osm(ciudad="La Plata, Argentina", 
                              output_path="data/raw/cervecerias_la_plata.geojson"):
    """
    Descarga cervecerías, bares y pubs de OSM, filtra por nombre (cerveza, brew, beer, malta),
    convierte geometrías no puntuales a centroides, guarda en EPSG:4326 y en GeoJSON.
    Si el archivo ya existe, lo carga directamente.
    """
    if os.path.exists(output_path):
        print(f"📂 Cervecerías ya existen en {output_path}, cargando archivo...")
        return gpd.read_file(output_path)

    print("📥 Descargando cervecerías desde OSM...")

    # Definir etiquetas para cervecerías y similares
    tags_cervecerias = {
        "amenity": ["bar", "pub", "restaurant"],
        "craft": ["brewery", "microbrewery"],
        "brewery": "yes"
    }

    # Descargar y filtrar por nombre
    cervecerias = ox.features_from_place(ciudad, tags_cervecerias)
    cervecerias = cervecerias[
        cervecerias["name"].str.contains("cervec|beer|brew|malta", case=False, na=False)
    ]

    # Convertir geometrías no puntuales a centroides
    cervecerias["geometry"] = cervecerias.geometry.apply(
        lambda geom: geom.centroid if geom.type != "Point" else geom
    )

    # Convertir CRS y guardar GeoJSON
    cervecerias = cervecerias.to_crs(epsg=4326)
    cervecerias.to_file(output_path, driver="GeoJSON")
    print(f"✅ Cervecerías guardadas en {output_path} ({len(cervecerias)} registros)")
    
    return cervecerias
