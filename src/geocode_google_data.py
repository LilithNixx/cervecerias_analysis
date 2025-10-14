# src/geocode_google_data.py
import os
import pandas as pd
import geopandas as gpd
from geopy.geocoders import Photon
from shapely.geometry import Point
from tqdm import tqdm
import time

def geocode_cervecerias_excel(input_excel="data/cervecerias.xlsx",
                               output_geojson="data/raw/cervecerias_google_la_plata.geojson"):
    """
    Geocodifica las cervecerías del Excel usando Photon y guarda un GeoJSON.
    Si el GeoJSON ya existe, lo carga directamente.
    """
    if os.path.exists(output_geojson):
        print(f"📂 GeoJSON ya existe en {output_geojson}, cargando archivo...")
        return gpd.read_file(output_geojson)

    print("📥 Geocodificando cervecerías desde Excel...")

    # Inicializar geocodificador
    geolocator = Photon(user_agent="cervecerias_la_plata", timeout=10)

    # Leer archivo Excel
    df = pd.read_excel(input_excel)

    # ---- Limpieza / estandarización de direcciones ----
    df["address_clean"] = (
        df["address"]
        .str.replace(r"\bDiag\.", "Diagonal", regex=True)
        .str.replace(r"\bAv\.", "Avenida", regex=True)
        .str.replace(r"\bCalle\b", "", regex=True)
        .str.replace(r"\s+", " ", regex=True)
    )

    # Crear listas para latitudes y longitudes
    latitudes = []
    longitudes = []

    # ---- Geocodificar usando Photon ----
    for direccion in tqdm(df["address_clean"], desc="Geocoding addresses"):
        try:
            location = geolocator.geocode(
                f"{direccion}, La Plata, Partido de La Plata, Buenos Aires, Argentina"
            )
            if location:
                latitudes.append(location.latitude)
                longitudes.append(location.longitude)
            else:
                latitudes.append(None)
                longitudes.append(None)
            time.sleep(1)  # pausa para no sobrecargar el servicio
        except Exception as e:
            print(f"Error geocoding {direccion}: {e}")
            latitudes.append(None)
            longitudes.append(None)

    # Agregar latitudes y longitudes al DataFrame
    df["latitude"] = latitudes
    df["longitude"] = longitudes

    # Crear GeoDataFrame
    gdf = gpd.GeoDataFrame(
        df,
        geometry=[Point(xy) if xy[0] is not None and xy[1] is not None else None
                  for xy in zip(df["longitude"], df["latitude"])],
        crs="EPSG:4326"
    )

    # Guardar en GeoJSON
    gdf.to_file(output_geojson, driver="GeoJSON")
    print(f"✅ GeoJSON creado: {len(gdf)} filas en {output_geojson}")

    return gdf
