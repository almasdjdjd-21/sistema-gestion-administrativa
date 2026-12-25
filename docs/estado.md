# Estado del proyecto

Última actualización: 24/12/2026 · Fase 1 terminada y **publicada** en el portafolio (proyecto 04).

## Hecho y funcionando

- [x] Carpeta independiente; no toca el portafolio ni los otros proyectos.
- [x] Generador de datos simulados con semilla fija (`scripts/p01_datos.py`): 13 tablas coherentes entre sí.
  - El stock nunca queda negativo.
  - Las ventas están limitadas por el stock.
  - La producción está limitada por los insumos.
- [x] Interfaz con 8 módulos, menú lateral (horizontal en celular) y selector de periodo.
- [x] Aviso de demostración visible en todas las pantallas.
- [x] Tablas con búsqueda, filtros, páginas y totales.
- [x] Formularios con validación en pantalla (campo por campo) y reglas del negocio. Si algo falla, no se guarda nada.
- [x] Flujos conectados:
  - [x] solicitud → aprobación → orden de compra → recepción (entrada + gasto + factura);
  - [x] orden de producción → registro (descuenta insumos por receta + entrada de terminado);
  - [x] tarea → en proceso → completada (a tiempo o fuera de plazo);
  - [x] documento → en revisión → archivado;
  - [x] movimiento financiero y ajuste de almacén.
- [x] 9 indicadores con fórmula, meta y cálculo visibles; comparativo por mes.
- [x] Controles de preparación de cierre (6 controles).
- [x] Reportes en CSV (Excel) e impresión o PDF; bitácora de cambios.
- [x] Guardado en el navegador (localStorage) con botón «Restablecer datos de ejemplo».
- [x] Editar tareas abiertas y anular con motivo: movimientos financieros, órdenes de compra emitidas y órdenes de producción sin terminar (etapa 5, 2026-12-25).
- [x] Copia de seguridad: «Guardar copia» descarga un .json y «Cargar copia» lo restaura (etapa 6, 2026-12-25).
- [x] Verificación automática:
  - 61 de 61 indicadores iguales entre Python y JavaScript;
  - 30 de 30 pruebas de reglas correctas.
- [x] Revisado en escritorio (1440 px) y celular (390 px).
- [x] Documentación: README, módulos, modelo de datos, indicadores, hoja de ruta y este archivo.

## Es demostración (funciona, pero con límites)

- Los datos se guardan **solo en el navegador** de quien lo usa; no se comparten.
- No hay usuarios ni permisos: cualquiera puede registrar o aprobar.
- Las fechas de los formularios están limitadas del 01/01/2026 al 30/04/2026, que es el periodo de la demo.
- El presupuesto es fijo, cargado en los datos; no se edita desde la pantalla.
- Los precios de venta y los costos son estándar y fijos. El kárdex muestra cantidades, no un costo promedio que cambie con cada compra.

## Pendiente (ver hoja de ruta)

- [x] Editar o anular registros con motivo (etapa 5).
- [x] Respaldo en JSON e importación de movimientos desde una plantilla de Excel en CSV (etapa 6).
- [ ] Servidor y base de datos compartida (etapa 7).
- [ ] Usuarios y roles (etapa 8).
- [x] Integración al portafolio como proyecto 04 (etapa 9): tarjeta, copia en `proyectos/sistema-gestion/`, Notion y perfil de GitHub.
- [x] Repositorio propio en GitHub: `almasdjdjd-21/sistema-gestion-administrativa`.

## Problemas encontrados y cómo se resolvieron

| Problema | Solución |
|---|---|
| Primera versión de los datos: se compraba el triple del mango que se usaba y los gastos duplicaban el presupuesto | Se ajustaron las compras al consumo real |
| La rotación salía 81 veces porque el inventario inicial tenía fecha 1 de enero | Se fechó el saldo inicial el 31/12/2025 |
| Las cajas de cartón se agotaban y frenaban la producción | Se subió la compra mensual de cajas |
| La página de pruebas podía borrar los datos guardados del usuario | Se agregó un «modo prueba» que no lee ni escribe en el navegador |
| Las tablas anchas se salían de la pantalla | Los textos largos bajan de línea; los códigos y las cifras no |
| En celular el menú horizontal ensanchaba toda la página | Se limitó el ancho de las columnas del diseño |
