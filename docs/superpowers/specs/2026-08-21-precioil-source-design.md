# Migración del scraper de gasolina a Precioil

## Objetivo

Sustituir `preciocombustible.es` por `precioil.es` en el informe de Zaragoza y en las cuatro estaciones destacadas, manteniendo sin cambios el formato del caption enviado a Telegram.

## Diseño

- Eliminar por completo el flujo nacional basado en `URL_SPAIN`: constante, función de descarga, importación, job diario y ruta de imagen nacional.
- Obtener los cuatro mínimos de Zaragoza desde `https://precioil.es/gasolineras-zaragoza`.
- En cada tarjeta `.fuel-card`, leer exclusivamente el primer resultado `.fuel-best` y mapear los títulos visibles a los nombres internos existentes.
- Obtener las cuatro estaciones destacadas desde sus nuevas fichas `estacion.php?id=...` y leer cada `article.flex-item` mediante `.header` y `.data`.
- Normalizar los precios al formato existente `1,509 €` y conservar `FUEL_ORDER`, los formateadores y la lógica de trofeos.

## Errores y compatibilidad

Los elementos incompletos se omiten y generan un aviso, igual que el comportamiento previo. Las URLs de estaciones se convierten en absolutas. Los nombres internos permanecen estables para no alterar snapshots, estadísticas ni captions.

## Verificación

Pruebas unitarias con HTML mínimo representativo de ambas páginas, comprobación de retirada del flujo España y prueba en vivo que descargue las cinco URLs, produzca los cuatro mínimos y genere el caption final.
