# Modelo de datos

Hay 13 tablas, cada una en un archivo de `data/` y también dentro de `web/js/datos.js`. Las genera `scripts/p01_datos.py` con una semilla fija, así que siempre salen los mismos datos.

- Fechas en formato `AAAA-MM-DD`.
- Montos en soles, sin IGV.
- Periodo: del 01/01/2026 al 31/03/2026, con algunas tareas y órdenes en abril.

## Diagrama de relaciones

```
trabajadores ─┬─< tareas
              ├─< documentos
              ├─< solicitudes ──1:1── ordenes_compra >── proveedores
              └─< produccion                │
                                            └─ al recibir crea ─> movimientos_almacen, movimientos, documentos
productos ─┬─< recetas (producto e insumo)
           ├─< movimientos_almacen
           ├─< solicitudes / ordenes_compra
           └─< produccion
categorias ─< movimientos
```

`A ─< B` quiere decir que un registro de A tiene muchos de B.

## Tablas maestras

| Tabla | Filas | Campos |
|---|---|---|
| `empresa` | 1 | nombre, nota («Empresa ficticia»), ruc (ficticio), ciudad, actividad, fecha_corte, periodo |
| `trabajadores` | 10 | **id** (T01…), nombre, cargo, area |
| `productos` | 9 | **id** (MP01…MP06 materias primas e insumos, PT01…PT03 terminados), nombre, tipo (MP/PT), unidad, stock_minimo, costo_unit, precio_venta |
| `recetas` | 11 | producto → productos.id (PT), insumo → productos.id (MP), cantidad por unidad |
| `proveedores` | 5 | **id** (PR01…), razon_social, rubro, ciudad, nota |
| `categorias` | 9 | **id** (C01…), nombre, tipo (Ingreso/Gasto), presupuesto_mensual |

## Tablas de movimientos

| Tabla | Filas* | Campos | Estados |
|---|---|---|---|
| `tareas` | 36 | **id** (TA-001), titulo, area, responsable → trabajadores, fecha_inicio, fecha_vencimiento, prioridad, estado, fecha_cierre | Pendiente, En proceso, Completada |
| `documentos` | 171 | **id** (DOC-0001), tipo, numero, fecha, area, responsable → trabajadores, descripcion, estado | Registrado, En revisión, Archivado |
| `movimientos` | 175 | **id** (MV-0001), fecha, tipo, categoria → categorias, descripcion, monto, documento (número de comprobante; vacío = falta) | Ingreso / Gasto |
| `solicitudes` | 38 | **id** (SOL-0001), fecha, area, solicitante → trabajadores, producto → productos, cantidad, motivo, estado | Pendiente, Aprobada, Atendida, Rechazada |
| `ordenes_compra` | 34 | **id** (OC-0001), solicitud → solicitudes, fecha, proveedor → proveedores, producto, cantidad, precio_unit, total, fecha_prevista, fecha_recepcion, estado | Emitida, Recibida |
| `movimientos_almacen` | 314 | **id** (MA-0001), fecha, producto → productos, tipo, cantidad, referencia (OC, factura de venta, orden de producción o «Saldo inicial»), observacion | Entrada / Salida |
| `produccion` | 39 | **id** (OP-001), fecha_creacion, fecha_programada, producto → productos (PT), responsable → trabajadores, cantidad_programada, cantidad_producida, horas_hombre, fecha_real, estado | Programada, En proceso, Terminada |

\* Número de filas en los datos de ejemplo.

## Reglas que mantienen los datos coherentes

- **Stock** = suma de entradas menos suma de salidas hasta una fecha. No se guarda: se calcula siempre desde `movimientos_almacen`.
- **Una compra recibida** tiene tres registros enlazados por el número de la OC:
  - una entrada en el almacén, con `referencia` = OC;
  - un gasto en la categoría C02, con el número de OC en la descripción;
  - una factura de compra en `documentos`.
- **Una orden de producción terminada** tiene varios registros con `referencia` = OP:
  - una salida por cada insumo de la receta;
  - una entrada del producto terminado.
- **Una venta** crea:
  - una salida de producto terminado, con `referencia` = factura;
  - un ingreso en C01;
  - una factura de venta.
- El **saldo inicial** está fechado el 31/12/2025, para que el inventario inicial de enero sea correcto.

## Datos simulados con intención

Para que la demostración tenga algo que mostrar, hay casos preparados a propósito:

- una OC de frascos con entrega atrasada y sin recibir;
- solicitudes pendientes, aprobada y rechazada;
- órdenes de producción que terminaron tarde y una todavía «en proceso» con fecha pasada;
- sobregasto en marzo en energía y mantenimiento;
- un gasto sin comprobante (28/03/2026);
- tareas vencidas o cerradas fuera de plazo;
- mermelada (PT02) bajo el stock mínimo al corte.
