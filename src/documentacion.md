# Proyecto de Análisis de Gimnasios en La Plata

## 1. Objetivo del análisis
Determina cuántas cervecerías hay en La Plata y si hay alguna zona donde esté libre para poner una.

---

## 2. Descripción de los datos
- **Fuente de datos 1:** Barrios
  - Columnas principales: 'element', 'id', 'name', 'place', 'population', etc.
- **Fuente de datos 2:** Directorio de cervecerias OSM  
  - Columnas principales: 'element', 'id', 'amenity', 'name', 'addr:city', 'addr:country',
       'addr:housenumber', 'addr:street', 'phone', 'brewery', etc.
  **Fuente de datos 3:** Directorio de cervecerias xlsx.
  - Columnas principales: 'name', 'address'.

- **Formato de datos:** GeoJSON.
- **Notas sobre los datos:** Se unieron los archivos barrios_la_plata.geojson y data/cervecerias.xlsx para expandir la cantidad de cervecerías disponibles.

---

## 3. Limpieza de datos
Lista los pasos de limpieza que realizaste. Ejemplo:  
- Se convirtió data/cervecerias.xlsx en data/raw/cervecerias_google_la_plata.geojson.  
- Se unió data/raw/cervecerias_google_la_plata.geojson con data/raw/cervecerias_la_plata.geojson.  
- Se convirtieron coordenadas CRS 
---

## 4. Transformaciones y cálculos
Documenta todos los pasos que realizaste para generar nuevas métricas o preparar los datos. Ejemplo:  

---

## 5. Supuestos y decisiones
Es importante explicar **por qué hiciste ciertas cosas**:  


---

## 6. Visualizaciones
Lista las visualizaciones que creaste y su propósito:  
- Mapa de gimnasios con buffer de cobertura poblacional → muestra áreas con alta o baja cobertura.  
- Gráfico de barras de gimnasios por barrio → compara cantidad de gimnasios con población.  
- Dashboard interactivo en Power BI → permite filtrar por barrio y tipo de gimnasio.

---

## 7. Testeo y validación
Explicá cómo verificaste que tus datos y cálculos sean correctos:  


---

## 8. Limitaciones y mejoras futuras
- Dificil conseguir las coordenadas de las cervecerías de forma gratuita.
- Creé un google sheet con direcciones para geolocalizarlas pero ni Nominatim ni Photon pudieron hacerlo de forma completa.

---

## 9. Resultados e insights
Aquí podés resumir las conclusiones principales de tu análisis. Ejemplo:  


---

## 10. Referencias

