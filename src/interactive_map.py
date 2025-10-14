# src/interactive_map.py
# ------------------------------------------
# Propósito: generar un mapa interactivo de cervecerías y barrios usando Folium
# ------------------------------------------

import folium
from folium.plugins import HeatMap

def generar_mapa(barrios, cervecerias, output_html="docs/mapa_cervecerias.html"):
    """
    Genera un mapa interactivo de La Plata con:
    - Polígonos de barrios
    - Marcadores de cervecerías
    - Heatmap de cervecerías
    Guarda el resultado en un archivo HTML.
    
    Parámetros:
    - barrios: GeoDataFrame de polígonos de barrios
    - cervecerias: GeoDataFrame de cervecerías (con geometría Point)
    - output_html: ruta del archivo HTML donde guardar el mapa
    """
    print("🗺️ Creando mapa interactivo...")

    # Crear el mapa centrado en La Plata
    mapa = folium.Map(location=[-34.9214, -57.9544], zoom_start=13)

    # Filtrar solo polígonos y multipolígonos para que no aparezcan marcadores
    barrios_poligonos = barrios[barrios.geometry.type.isin(["Polygon", "MultiPolygon"])]

    # Agregar polígonos de barrios al mapa
    folium.GeoJson(
        barrios_poligonos,
        name='Barrios',
        style_function=lambda x: {
            'fillColor': 'blue',  # color de relleno del polígono
            'color': 'black',     # color del borde del polígono
            'weight': 1,          # grosor del borde
            'fillOpacity': 0.1    # transparencia del relleno
        }
    ).add_to(mapa)

    # Filtrar cervecerías con geometría válida
    cervecerias_validas = cervecerias[cervecerias.geometry.notnull()]

    # Agregar marcadores de cervecerías
    for _, row in cervecerias_validas.iterrows():
        folium.Marker(
            location=[row.geometry.y, row.geometry.x],
            popup=row.get('name', 'Cervecería sin nombre'),
            icon=folium.Icon(color='green', icon='beer', prefix='fa')
        ).add_to(mapa)

    # Agregar HeatMap
    heat_data = [[row.geometry.y, row.geometry.x] for _, row in cervecerias_validas.iterrows()]
    HeatMap(heat_data).add_to(mapa)

    # Agregar control de capas
    folium.LayerControl().add_to(mapa)

    # Guardar el mapa
    mapa.save(output_html)
    print(f"✅ Mapa guardado en {output_html}")

    return mapa
