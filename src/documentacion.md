Proyecto de Análisis de Cervecerías en La Plata
1. Objetivo del análisis

Determinar cuántas cervecerías hay en La Plata, identificar zonas con mayor concentración y detectar áreas con baja presencia, donde podría ser interesante establecer una nueva cervecería.

2. Descripción de los datos

Fuente de datos 1: Barrios

Columnas principales: 'element', 'id', 'name', 'place', 'population', etc.

Fuente de datos 2: Directorio de cervecerías OSM

Columnas principales: 'element', 'id', 'amenity', 'name', 'addr:city', 'addr:country',
'addr:housenumber', 'addr:street', 'phone', 'brewery', etc.

Fuente de datos 3: Directorio de cervecerías en Excel (.xlsx)

Columnas principales: 'name', 'address'.

Formato de datos: GeoJSON.

Notas sobre los datos: Se combinaron los datos de OSM y del Excel para tener un conjunto más completo de cervecerías en La Plata.

3. Limpieza de datos

Pasos realizados:

Estandarización de direcciones en el Excel (data/cervecerias.xlsx) para mejorar la geocodificación.

Conversión del Excel en GeoJSON: data/raw/cervecerias_google_la_plata.geojson.

Conversión de geometrías no puntuales a centroides.

Combinación de cervecerias_google_la_plata.geojson y cervecerias_la_plata.geojson en cervecerias_combinadas.geojson.

Conversión de todos los GeoDataFrames a CRS EPSG:4326 para consistencia espacial.

4. Transformaciones y cálculos

Se generaron buffers de 500 metros alrededor de cada cervecería para analizar áreas de influencia o cobertura.

Se prepararon capas diferenciadas para barrios, cervecerías y heatmap de densidad.

Se filtraron únicamente geometrías válidas para evitar errores en la visualización.

5. Supuestos y decisiones

Se asumió que todas las cervecerías del Excel estaban activas y operativas.

Se decidió filtrar cervecerías de OSM por nombres que contengan “cervec”, “brew”, “beer” o “malta” para evitar incluir bares no relacionados con cerveza artesanal.

Los buffers se calcularon en metros directamente sobre EPSG:4326; para análisis más precisos en áreas grandes, sería recomendable reproyectar a un CRS métrico local.

6. Visualizaciones

Mapa interactivo de La Plata: muestra polígonos de barrios, marcadores de cervecerías y un heatmap de concentración.

Control de capas: permite activar o desactivar los marcadores para visualizar mejor el heatmap.

Buffers (no visibles en el video final): muestran áreas de influencia de 500 m alrededor de cada cervecería.

7. Testeo y validación

Se verificó la cantidad de cervecerías antes y después de combinar los datasets (OSM + Excel) para confirmar que no se perdieron registros.

Se revisaron coordenadas geocodificadas y se compararon con direcciones originales del Excel para detectar errores o valores nulos.

Se comprobó que todos los GeoDataFrames usaran el mismo CRS antes de combinar y generar buffers.

8. Limitaciones y mejoras futuras

La geocodificación gratuita tiene limitaciones; algunas direcciones no pudieron resolverse completamente.

Los buffers no se visualizaron en el mapa final, se podría mejorar agregándolos como capa interactiva.

El análisis de densidad podría enriquecerse considerando población por barrio o flujo de personas.

9. Resultados e insights

Se detectaron zonas con alta concentración de cervecerías, principalmente en el centro y áreas comerciales.

Existen barrios con poca o ninguna presencia de cervecerías, lo que podría indicar oportunidades de mercado.

El heatmap permite identificar rápidamente los “hotspots” de la ciudad, útil para estudios de competencia o expansión.

10. Referencias

OpenStreetMap

Geopandas Documentation

Folium Documentation

Datos propios de Excel: data/cervecerias.xlsx