# src/app.py
# ------------------------------------------
# Aplicación principal para generar mapa de cervecerías de La Plata
# ------------------------------------------

from get_data import descargar_barrios, descargar_cervecerias_osm
from geocode_google_data import geocode_cervecerias_excel  # usando Photon
from combine_datasets import combinar_cervecerias
from interactive_map import generar_mapa
from process import generar_buffer  # función para buffers opcionales

def main():
    print("🚀 Iniciando flujo completo...")

    # 1️⃣ Descargar barrios desde OSM
    barrios = descargar_barrios()

    # 2️⃣ Descargar cervecerías desde OSM
    descargar_cervecerias_osm()

    # 3️⃣ Geocodificar cervecerías del Excel con Photon
    geocode_cervecerias_excel()  # genera el GeoJSON correspondiente

    # 4️⃣ Combinar datasets de cervecerías
    cervecerias_combinadas = combinar_cervecerias()

    # 5️⃣ Crear buffers de cervecerías
    generar_buffer("data/processed/cervecerias_combinadas.geojson", distancia=500)

    # 6️⃣ Generar mapa interactivo
    generar_mapa(
        barrios=barrios,
        cervecerias=cervecerias_combinadas
    )

    print("🎉 Flujo completo finalizado.")

if __name__ == "__main__":
    main()
