Análisis de Cervecerías en La Plata
Descripción

Este proyecto analiza la distribución de cervecerías en La Plata (Argentina) combinando datos de OpenStreetMap (OSM) y un directorio propio en Excel.
Genera un mapa interactivo que incluye:

Polígonos de barrios.

Marcadores de cervecerías (activables/desactivables).

Heatmap de concentración de cervecerías.

Buffers de 500 m alrededor de cada cervecería (para análisis de cobertura).

El objetivo es identificar zonas saturadas y áreas con baja presencia de cervecerías, útil para estudios de mercado o expansión de negocios.

src/
  ├─ app.py               # Archivo principal que ejecuta todo el flujo
  ├─ get_data.py          # Descarga datos de barrios y cervecerías OSM
  ├─ geocode_google_data.py # Geocodifica direcciones desde Excel
  ├─ combine_datasets.py  # Combina datasets OSM y Excel
  ├─ process.py           # Genera buffers alrededor de cervecerías
  └─ interactive_map.py   # Crea mapa interactivo con Folium

data/
  ├─ raw/                 # Datos originales descargados o generados
  ├─ processed/           # Datos procesados (combinados y buffers)
docs/
  └─ mapa_cervecerias.html # Mapa final interactivo


Instalación

Clonar el repositorio:

git clone https://github.com/LilithNixx/cervecerias_analysis.git

2. Crear un entorno virtual e instalar dependencias:

python -m venv venv
venv\Scripts\activate   # Windows
# o
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt

Uso

Ejecutar el flujo completo con:

python src/app.py

Esto hará:

Descargar datos de barrios y cervecerías (si no existen).

Geocodificar direcciones del Excel (solo si no se hizo previamente).

Combinar datasets y generar buffers de 500 m.

Crear el mapa interactivo docs/mapa_cervecerias.html.

Abrir docs/mapa_cervecerias.html en cualquier navegador para explorar el mapa.

Resultados

Mapa interactivo con barrios, cervecerías y heatmap.

Archivo GeoJSON con cervecerías combinadas (data/processed/cervecerias_combinadas.geojson).

Archivo GeoJSON con buffers de 500 m (data/processed/buffer_500m.geojson).

Notas

Los buffers no se muestran en el video final, pero están disponibles en data/processed.

La geocodificación depende de servicios gratuitos (Photon) y puede tener limitaciones.