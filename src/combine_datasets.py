# src/combine_datasets.py
# ------------------------------------------
# Propósito: unir cervecerías de OSM con las geocodificadas del Excel
# ------------------------------------------

import pandas as pd
import geopandas as gpd

def combinar_cervecerias(osm_path="data/raw/cervecerias_la_plata.geojson",
                         excel_path="data/raw/cervecerias_google_la_plata.geojson",
                         output_path="data/processed/cervecerias_combinadas.geojson"):
    """
    Combina las cervecerías de OSM con las cervecerías geocodificadas del Excel.
    Guarda el resultado como GeoJSON y devuelve un GeoDataFrame.
    """
    print("🔗 Leyendo cervecerías desde OSM...")
    cervecerias_osm = gpd.read_file(osm_path)

    print("🔗 Leyendo cervecerías geocodificadas (Excel/Photon)...")
    cervecerias_excel = gpd.read_file(excel_path)

    print("🔗 Combinando datasets...")
    cervecerias_combinadas = gpd.GeoDataFrame(
        pd.concat([cervecerias_osm, cervecerias_excel], ignore_index=True),
        crs=cervecerias_osm.crs  # conservar el CRS original
    )

    # Guardar el resultado
    cervecerias_combinadas.to_file(output_path, driver="GeoJSON")
    print(f"✅ Archivo combinado guardado en {output_path} ({len(cervecerias_combinadas)} filas)")

    return cervecerias_combinadas
