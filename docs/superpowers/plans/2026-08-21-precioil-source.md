# Precioil Source Migration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Migrar los datos de gasolina de Zaragoza y las cuatro estaciones destacadas a precioil.es sin cambiar el formato de Telegram.

**Architecture:** Dos parsers BeautifulSoup independientes consumen el ranking municipal y las fichas de estación. Ambos normalizan etiquetas y precios al contrato ya usado por los formateadores.

**Tech Stack:** Python, requests, BeautifulSoup, asyncio, unittest.

## Global Constraints

- Mantener sin cambios el formato de `format_combined_telegram`.
- Eliminar todos los elementos directamente asociados a `URL_SPAIN`.
- Seleccionar `.fuel-best`, el primer resultado presentado por Precioil en cada combustible.

---

### Task 1: Contratos de parsing

**Files:**
- Create: `tests/test_gasolina_scraper.py`
- Modify: `services/gasolina_scraper.py`

**Interfaces:**
- Consumes: HTML de `gasolineras-zaragoza` y de `estacion.php`.
- Produces: `_parse_cheapest_block(html) -> dict[str, dict]` y `_parse_station_block(html) -> dict[str, str]`.

- [x] Escribir fixtures HTML mínimos con las clases reales y aserciones de nombres, dirección, URL y precio.
- [x] Ejecutar `python -m unittest tests.test_gasolina_scraper -v` y confirmar fallos por el parser antiguo.
- [x] Implementar selectores `.fuel-card`, `.fuel-best`, `.flex-item`, alias de combustible y normalización del precio.
- [x] Repetir la prueba y confirmar que pasa.

### Task 2: Fuentes y retirada de España

**Files:**
- Modify: `services/gasolina_scraper.py`
- Modify: `services/gasolina_scheduler.py`
- Test: `tests/test_gasolina_scraper.py`

**Interfaces:**
- Produces: `URL_ZGZA`, `URLS_TOP`, `fetch_zaragoza_cheapest()` y `fetch_top_stations()` apuntando exclusivamente a Precioil.

- [x] Añadir aserciones exactas para las cinco URLs nuevas y ausencia de `URL_SPAIN`/`fetch_spain_cheapest`.
- [x] Ejecutar la prueba y confirmar que falla con las constantes antiguas.
- [x] Cambiar las URLs y retirar constante, función, importación, job e imagen de España.
- [x] Ejecutar toda la suite con `python -m unittest discover -s tests -v`.

### Task 3: Verificación real y limpieza

**Files:**
- Verify: `services/gasolina_scraper.py`
- Verify: `services/gasolina_scheduler.py`

**Interfaces:**
- Consumes: las cinco páginas públicas actuales de precioil.es.
- Produces: caption HTML de Telegram con cuatro mínimos y cuatro estaciones top.

- [x] Ejecutar una llamada real a `fetch_zaragoza_cheapest`, `fetch_top_stations` y `format_combined_telegram`.
- [x] Confirmar cuatro combustibles en el bloque mínimo y datos no vacíos para las cuatro estaciones.
- [x] Revisar `git diff --check`, buscar referencias residuales a España y borrar archivos temporales.
