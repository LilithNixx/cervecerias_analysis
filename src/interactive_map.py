import folium
from folium.plugins import HeatMap

def generar_mapa(barrios, cervecerias, buffers=None, output_html="docs/mapa_cervecerias.html"):
    """
    Genera un mapa interactivo de La Plata con:
    - Polígonos de barrios
    - Marcadores de cervecerías (opcionalmente activables/desactivables)
    - Buffers de cervecerías (opcional)
    - Heatmap de cervecerías
    """
    print("🗺️ Creando mapa interactivo...")

    # Crear mapa centrado en La Plata
    mapa = folium.Map(location=[-34.9214, -57.9544], zoom_start=13)

    # Agregar polígonos de barrios
    barrios_poligonos = barrios[barrios.geometry.type.isin(["Polygon", "MultiPolygon"])]
    folium.GeoJson(
        barrios_poligonos,
        name='Barrios',
        style_function=lambda x: {
            'fillColor': 'blue',
            'color': 'black',
            'weight': 1,
            'fillOpacity': 0.1
        }
    ).add_to(mapa)

    # Capa de marcadores de cervecerías
    cervecerias_fg = folium.FeatureGroup(name="Cervecerías")
    for _, row in cervecerias[cervecerias.geometry.notnull()].iterrows():
        folium.Marker(
            location=[row.geometry.y, row.geometry.x],
            popup=row.get('name', 'Cervecería sin nombre'),
            icon=folium.Icon(color='green', icon='beer', prefix='fa')
        ).add_to(cervecerias_fg)
    cervecerias_fg.add_to(mapa)

    # Capa de buffers (si se pasa GeoDataFrame)
    if buffers is not None:
        buffers_fg = folium.FeatureGroup(name="Buffers 500m", show=False)
        folium.GeoJson(
            buffers,
            style_function=lambda x: {
                'fillColor': 'orange',
                'color': 'orange',
                'weight': 1,
                'fillOpacity': 0.2
            }
        ).add_to(buffers_fg)
        buffers_fg.add_to(mapa)

    # HeatMap
    heat_data = [[row.geometry.y, row.geometry.x] for _, row in cervecerias[cervecerias.geometry.notnull()].iterrows()]
    HeatMap(heat_data, name="Heatmap").add_to(mapa)

    # Control de capas
    folium.LayerControl().add_to(mapa)

    # Guardar mapa
    mapa.save(output_html)
    print(f"✅ Mapa guardado en {output_html}")

    return mapa
