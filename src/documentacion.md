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
- Se eliminaron filas con coordenadas vacías.  
- Se corrigieron nombres de barrios para que coincidan con los del censo.  
- Se eliminaron columnas no utilizadas: `telefono`, `web`, `horarios`.  
- Se reemplazaron valores faltantes en `capacidad` por la media.

---

## 4. Transformaciones y cálculos
Documenta todos los pasos que realizaste para generar nuevas métricas o preparar los datos. Ejemplo:  
- Se creó la columna `densidad_poblacion = poblacion / area_km2`.  
- Se calcularon buffers de 500 y 1000 metros alrededor de cada gimnasio.  
- Se unieron datos de censo y gimnasios mediante `spatial join`.  
- Se calcularon totales de gimnasios por barrio y cobertura poblacional.

---

## 5. Supuestos y decisiones
Es importante explicar **por qué hiciste ciertas cosas**:  
- Los gimnasios sin coordenadas fueron descartados.  
- Se asumió que cada gimnasio tiene zona de influencia circular.  
- Se consideraron barrios con población >1000 habitantes para algunos cálculos.

---

## 6. Visualizaciones
Lista las visualizaciones que creaste y su propósito:  
- Mapa de gimnasios con buffer de cobertura poblacional → muestra áreas con alta o baja cobertura.  
- Gráfico de barras de gimnasios por barrio → compara cantidad de gimnasios con población.  
- Dashboard interactivo en Power BI → permite filtrar por barrio y tipo de gimnasio.

---

## 7. Testeo y validación
Explicá cómo verificaste que tus datos y cálculos sean correctos:  
- Comparación de totales de gimnasios con la fuente oficial.  
- Verificación de valores extremos o inconsistentes en densidad poblacional.  
- Chequeo de uniones correctas entre datasets.

---

## 8. Limitaciones y mejoras futuras
- Falta de datos completos para algunos barrios.  
- Supuestos simplificados sobre la zona de influencia de cada gimnasio.  
- Posibilidad de incluir más variables (precios, horarios, especialidades) para análisis más completo.

---

## 9. Resultados e insights
Aquí podés resumir las conclusiones principales de tu análisis. Ejemplo:  
- Algunos barrios tienen cobertura insuficiente de gimnasios.  
- La mayor concentración de gimnasios se encuentra en el centro de la ciudad.  
- Recomendaciones para ubicación de nuevos gimnasios.

---

## 10. Referencias
- [Datos abiertos de La Plata](https://datos.laplata.gob.ar)  
- [Censo 2023](https://www.indec.gob.ar)  
- Directorio de gimnasios locales
