¡Perfecto! Te armo **el README completo en Markdown listo para copiar y pegar** tal cual. Todo va en un mismo bloque, no hace falta copiarlo por partes. Solo asegúrate de que las imágenes (`map1.png`, `map2.png`, `map3.png`, `map4.png`) estén en la carpeta `docs/` como mencionaste.

```markdown
# Análisis de Cervecerías en La Plata

## Descripción

Este proyecto analiza la distribución de cervecerías en La Plata (Argentina) combinando datos de OpenStreetMap (OSM) y un directorio propio en Excel.  
Genera un mapa interactivo que incluye:

- Polígonos de barrios.
- Marcadores de cervecerías (activables/desactivables).
- Heatmap de concentración de cervecerías.
- Buffers de 500 m alrededor de cada cervecería (para análisis de cobertura).

El objetivo es identificar zonas saturadas y áreas con baja presencia de cervecerías, útil para estudios de mercado o expansión de negocios.

## Estructura del proyecto

```

src/
├─ app.py                  # Archivo principal que ejecuta todo el flujo
├─ get_data.py             # Descarga datos de barrios y cervecerías OSM
├─ geocode_google_data.py  # Geocodifica direcciones desde Excel
├─ combine_datasets.py     # Combina datasets OSM y Excel
├─ process.py              # Genera buffers alrededor de cervecerías
└─ interactive_map.py      # Crea mapa interactivo con Folium

data/
├─ raw/                    # Datos originales descargados o generados
├─ processed/              # Datos procesados (combinados y buffers)
docs/
└─ mapa_cervecerias.html   # Mapa final interactivo

````

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/LilithNixx/cervecerias_analysis.git
````

Crear un entorno virtual e instalar dependencias:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

## Uso

Ejecutar el flujo completo:

```bash
python src/app.py
```

Esto hará:

* Descargar datos de barrios y cervecerías (si no existen).
* Geocodificar direcciones del Excel (solo si no se hizo previamente).
* Combinar datasets y generar buffers de 500 m.
* Crear el mapa interactivo `docs/mapa_cervecerias.html`.

Abrir `docs/mapa_cervecerias.html` en cualquier navegador para explorar el mapa.

## Resultados

* Mapa interactivo con barrios, cervecerías y heatmap.
* Archivo GeoJSON con cervecerías combinadas (`data/processed/cervecerias_combinadas.geojson`).
* Archivo GeoJSON con buffers de 500 m (`data/processed/buffer_500m.geojson`).

## Limpieza y transformación de datos

* Se convirtió `data/cervecerias.xlsx` en `data/raw/cervecerias_google_la_plata.geojson`.
* Se unió `data/raw/cervecerias_google_la_plata.geojson` con `data/raw/cervecerias_la_plata.geojson`.
* Se convirtieron todas las geometrías a CRS EPSG:4326.
* Se generaron buffers de 500 m alrededor de cada cervecería.

## Visualizaciones

El proyecto genera un mapa interactivo de La Plata con diferentes vistas y capas:

* **Mapa general con barrios y cervecerías:**
  ![Mapa 1](docs/map1.png)

* **Vista del heatmap de cervecerías:**
  ![Mapa 2](docs/map2.png)

* **Marcadores activables/desactivables de cervecerías:**
  ![Mapa 3](docs/map3.png)


> Nota: Los buffers están disponibles en `data/processed/buffer_500m.geojson`, pero no se ven en el video final.

## Supuestos y decisiones

* Se combinan datos de OSM y un directorio propio para tener mayor cobertura.
* Se usan servicios gratuitos de geocodificación (Photon), que pueden no encontrar todas las direcciones.
* Los marcadores de cervecerías se pueden activar o desactivar para no saturar el mapa.

## Limitaciones y mejoras futuras

* Limitaciones en la geocodificación gratuita.
* Los buffers no se muestran directamente en el video, aunque sí están en los archivos procesados.
* Posible expansión para análisis más avanzado de saturación de cervecerías por barrio.

## Referencias

* OpenStreetMap: [https://www.openstreetmap.org/](https://www.openstreetmap.org/)
* Photon Geocoder: [https://photon.komoot.io/](https://photon.komoot.io/)
* Folium: [https://python-visualization.github.io/folium/](https://python-visualization.github.io/folium/)


