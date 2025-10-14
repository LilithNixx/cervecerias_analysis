# src/process.py
import geopandas as gpd

def generar_buffer(cervecerias_path="data/processed/cervecerias_combinadas.geojson",
                    output_path="data/processed/buffer_500m.geojson",
                    distancia=500):
    # Cargar cervecerías
    cervecerias = gpd.read_file(cervecerias_path)
    cervecerias = cervecerias.to_crs(epsg=4326)

    # Crear buffers
    buffer_500m = cervecerias.buffer(distancia)

    # Guardar como GeoDataFrame
    buffer_500m_gdf = gpd.GeoDataFrame(geometry=buffer_500m, crs="EPSG:4326")
    buffer_500m_gdf.to_file(output_path, driver="GeoJSON")
    print(f"Buffer de {distancia} m generado y guardado en {output_path}")
    return buffer_500m_gdf
