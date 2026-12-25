# Módulos del sistema

Cada módulo es un archivo en `web/js/modulos/`. Todos leen los mismos datos, que viven en `estado.js`. Las fórmulas están en `calculos.js`.

El **selector de periodo**, arriba a la derecha, tiene cuatro opciones: enero, febrero, marzo o el primer trimestre de 2026. Todas las cifras del periodo cambian según lo que elijas.

Las alertas y los pendientes se miden **a la fecha de corte**, el 31/03/2026.

---

## 01 · Panel

**Para qué sirve:** ver en un minuto cómo va la empresa y qué hay que atender.

- 8 tarjetas:
  - ingresos, gastos y resultado;
  - ejecución del presupuesto;
  - cumplimiento de tareas;
  - eficiencia de producción;
  - compras pendientes;
  - productos bajo mínimo.
- Alertas al corte. Cada una lleva al módulo donde se resuelve:
  - tareas vencidas;
  - órdenes de compra atrasadas;
  - stock bajo el mínimo;
  - producción retrasada;
  - solicitudes por aprobar;
  - movimientos sin comprobante;
  - sobregasto.
- Gráfico de ingresos y gastos por mes.
- Próximos vencimientos y existencias frente al mínimo.

**Datos que usa:** movimientos, tareas, órdenes de compra, solicitudes, producción y movimientos de almacén.

## 02 · Gestión administrativa

**Para qué sirve:** que cada pendiente tenga dueño, fecha y estado.

- **Tareas y pendientes**:
  - buscar y filtrar por estado, área y situación (vencida, en plazo, a tiempo, fuera de plazo);
  - crear una tarea (con validación);
  - pasarla a «en proceso»;
  - completarla con su fecha de cierre. Si se cierra después del vencimiento, cuenta como fuera de plazo.
- **Documentos**:
  - registro de facturas, contratos, informes y recibos;
  - estados Registrado → En revisión → Archivado;
  - no acepta números duplicados.
- **Por responsable**: tareas, abiertas, vencidas y porcentaje de cumplimiento de cada trabajador.

**Datos que usa:** `tareas`, `documentos` y `trabajadores`.

## 03 · Gestión financiera

**Para qué sirve:** saber cuánto entra, cuánto sale, en qué se gasta y si hay todo listo para cerrar el mes.

- **Ingresos y gastos**: lista con categoría y comprobante, filtros, total neto, nuevo movimiento con validación (la categoría debe ser del mismo tipo), CSV, plantilla e importación desde Excel (ver abajo).
- **Presupuesto vs real**: por categoría, con la diferencia, el porcentaje de ejecución y un gráfico.
- **Resumen mensual**: ingresos, gastos, resultado y margen de cada mes. Incluye un estado de resultados simplificado por categoría.
- **Preparación de cierre**: 6 controles con «Cumple / No cumple» y el detalle de qué falta:
  1. movimientos sin comprobante;
  2. compras recibidas sin gasto;
  3. documentos en revisión;
  4. tareas de Finanzas abiertas;
  5. órdenes de compra abiertas;
  6. gasto sobre el presupuesto.

  Al lado, la lista de tareas de cierre: conciliación, impuestos, planilla y cierre del periodo.

**Datos que usa:** `movimientos`, `categorias`, `ordenes_compra`, `documentos` y `tareas`.

## 04 · Compras

**Para qué sirve:** seguir cada compra desde que se pide hasta que llega.

- **Solicitudes**:
  - crear una solicitud (muestra el stock actual como referencia);
  - aprobarla o rechazarla;
  - generar la orden de compra desde una solicitud aprobada. Calcula el total y alerta si el precio es más del triple del costo de referencia.
- **Órdenes de compra**: seguimiento con cuatro estados (en plazo, retrasada, a tiempo, llegó tarde).
  - **Recibir** crea a la vez la entrada al almacén, el gasto y la factura de compra.
  - No se puede recibir dos veces la misma orden.
  - Se pueden descargar en CSV.
- **Proveedores**: órdenes, monto comprado en el periodo, órdenes abiertas y puntualidad de entrega.

**Datos que usa:** `solicitudes`, `ordenes_compra`, `proveedores` y `productos`. Al recibir una orden, también escribe en `movimientos_almacen`, `movimientos` y `documentos`.

## 05 · Almacén

**Para qué sirve:** saber qué hay, cuánto vale y qué se está acabando.

- **Existencias**:
  - stock de cada producto, igual a entradas menos salidas;
  - mínimo y cobertura;
  - valor a costo estándar;
  - estado: Normal, Cerca del mínimo (menos del 130 %), Bajo mínimo o Agotado.
- **Kárdex por producto**: cada entrada y salida con su saldo acumulado.
- **Historial**: todos los movimientos, con filtros por tipo, producto y motivo. Se puede descargar en CSV.
- **Entrada o salida manual**, para ajustes:
  - una salida no puede dejar el stock negativo, ni en esa fecha ni después;
  - el formulario muestra lo disponible para la fecha elegida.

**Datos que usa:** `productos` y `movimientos_almacen`.

## 06 · Operaciones y producción

**Para qué sirve:** planificar la producción, registrar lo que se hizo y ver los retrasos.

- **Órdenes de producción**:
  - crear una orden, que muestra los insumos que va a necesitar;
  - iniciarla;
  - **registrar lo producido**.
- Al registrar lo producido:
  - se descuentan los insumos según la receta y entra el producto terminado al almacén;
  - si no alcanzan los insumos, no se registra nada y se explica qué falta;
  - no se puede producir más del 110 % de lo programado.
- Retraso en días y situación de cada orden.
- **Cumplimiento por producto**: eficiencia, porcentaje a tiempo y productividad, con un gráfico de programado vs producido.
- **Recetas**: los insumos que lleva cada producto y su costo.

**Datos que usa:** `produccion`, `recetas`, `productos`, `trabajadores` y `movimientos_almacen`.

## 07 · Indicadores

**Para qué sirve:** medir la gestión con números que cualquiera puede comprobar.

- 9 indicadores. Cada uno muestra su valor, su meta, si «Cumple» o «No cumple», la fórmula y los números que usa:
  - cumplimiento de actividades;
  - gasto vs presupuesto;
  - margen;
  - eficiencia operativa;
  - órdenes a tiempo;
  - productividad;
  - rotación de terminados;
  - compras pendientes;
  - productos bajo mínimo.
- Comparativo de enero, febrero, marzo y el trimestre.

Fórmulas completas: [indicadores.md](indicadores.md).

## 08 · Reportes

**Para qué sirve:** entregar la información ordenada a un jefe o a otra área.

- Reporte administrativo, financiero, de inventarios, operativo y resumen mensual. Cada uno tiene un resumen arriba y una tabla con el detalle.
- **Descargar CSV**, que se abre con Excel.
- **Imprimir o guardar PDF**. Al imprimir se ocultan el menú y los botones.
- **Bitácora de cambios**: lo que hiciste en este navegador, con fecha y hora.

---

## Corregir, anular y guardar una copia

**Corregir sin borrar.** En un sistema administrativo no se borra un registro, porque se pierde el rastro. Aquí:

- **Tareas abiertas:** botón «Editar» para cambiar el título, el responsable, la prioridad o el vencimiento. Una tarea completada ya no se edita.
- **Anular con motivo:** el registro queda a la vista, marcado como anulado, y el motivo se guarda en el registro y en la bitácora.
  - Gasto o ingreso (Finanzas): deja de contar en el resultado, el presupuesto y el cierre. El gasto que viene de recibir una orden de compra no se anula por separado, porque el almacén ya registró la entrada.
  - Orden de compra emitida (Compras): la solicitud vuelve a «Aprobada» para emitir otra orden.
  - Orden de producción sin terminar (Operaciones): deja de contar como retrasada y no descuenta insumos.

**Copia de seguridad** (menú lateral):

- **↓ Guardar copia** descarga un archivo `.json` con todos los datos de este navegador.
- **↑ Cargar copia** lo restaura. Antes de reemplazar los datos, comprueba que el archivo sea una copia de este sistema; si no lo es, no cambia nada.

## Importar movimientos desde Excel

En Finanzas → Ingresos y gastos:

1. **↓ Plantilla** descarga un CSV con las columnas Fecha, Tipo, Categoría, Descripción, Comprobante y Monto, y dos filas de ejemplo.
2. Se llena en Excel y se guarda como CSV (con `;` o `,`, en UTF-8 o ANSI).
3. **↑ Importar CSV** revisa el archivo completo antes de guardar:
   - acepta fechas `2026-03-28` o `28/03/2026`, montos `850,50`, `1.200,00` o `1,200.00`, y la categoría por nombre (sin importar mayúsculas ni tildes) o por código (`C04`);
   - aplica las mismas reglas que el formulario: la categoría debe ser del tipo correcto, la fecha debe existir y estar en el periodo, y el monto debe ser mayor que cero;
   - rechaza filas que ya están registradas o que se repiten dentro del archivo, para no duplicar.
4. Si una fila tiene un problema, **no se registra ninguna** y se muestra la lista de filas con el motivo, para corregirlas en Excel. Si todo está bien, se muestra cuántos ingresos y gastos se van a registrar y por cuánto, antes de confirmar.
5. La importación queda en la bitácora, con el rango de códigos creados.
