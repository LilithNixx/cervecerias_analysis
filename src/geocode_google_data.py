import pandas as pd
from geopy.geocoders import Nominatim
from tqdm import tqdm
import geopandas as gpd 
from shapely.geometry import Point

#Inicializar geocodificador
geolocator = Nominatim(user_agent="cervecerias_la_plata")

#Leer archivo Excel
df = pd.read_excel("data/cervecerias.xlsx")

#Crear listas para latitudes y longitudes
latitudes = []
longitudes = []

#Geocodificar cada dirección
for direccion in tqdm(df['address'], desc="Geocoding addresses"):
    try:
        location = geolocator.geocode(f"{direccion}, La Plata, Buenos Aires, Argentina")
        if location:
            latitudes.append(location.latitude)
            longitudes.append(location.longitude)
        else:
            latitudes.append(None)
            longitudes.append(None)
    except Exception as e:
        print(f"Error geocoding {direccion}: {e}")
        latitudes.append(None)
        longitudes.append(None)
        
#Agregar latitudes y longitudes al DataFrame
df['latitude'] = latitudes
df['longitude'] = longitudes

#Convertir a GeoDataFrame
gdf = gpd.GeoDataFrame(
    df,
    geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
    crs="EPSG:4326"
)

#Guardar como GeoJSON
gdf.to_file("data/raw/cervecerias_google_la_plata.geojson", driver="GeoJSON")
print("Cervecerías geocodificadas guardadas en data/raw/cervecerias_google_la_plata.geojson")