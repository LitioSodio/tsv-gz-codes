# Extract columns from .gz (TSV) — `extract_columns_from_gz.py`

## Descripción
Pequeño script en Python que abre un archivo TSV comprimido en `.gz`, extrae la **columna 1** y la **columna 4** (índices 0 y 3) y guarda el resultado en un archivo `.tsv` nuevo. Ideal para preprocesar tablas grandes descargadas en formato comprimido.

---

## Requisitos
- Python 3.7+  
- Módulo estándar `gzip` (no requiere instalaciones externas)

---

## Uso (básico)
1. Guarda el script (por ejemplo `extract_columns_from_gz.py`) en la misma carpeta donde está tu archivo `.gz`.  
2. Asegúrate de que el archivo de entrada sea un TSV comprimido, por ejemplo `levadura.gz`.  
3. Ejecuta:
```bash
python extract_columns_from_gz.py
