# Indicadores: fórmulas y valores esperados

Las fórmulas están escritas dos veces y dan el mismo resultado:

- en Python, en `scripts/p01_datos.py` (función `kpis`);
- en JavaScript, en `web/js/calculos.js` (función `kpis`).

`scripts/p02_verificar.py` compara las dos versiones, con una tolerancia de ±0,011 por redondeo. Resultado actual: **61 de 61 iguales**.

## Fórmulas

| Indicador | Fórmula | Meta de referencia |
|---|---|---|
| Ingresos / Gastos | Suma de movimientos de cada tipo con fecha dentro del periodo | — |
| Resultado | Ingresos − gastos | ≥ 0 |
| Ejecución del presupuesto | Gastos ÷ (suma de presupuestos mensuales de gasto × meses del periodo) × 100 | ≤ 100 % |
| Cumplimiento de actividades | Tareas que **vencen** en el periodo, completadas con fecha de cierre ≤ vencimiento ÷ tareas que vencen en el periodo × 100 | ≥ 85 % |
| Eficiencia operativa | Unidades producidas ÷ unidades programadas × 100, en órdenes **terminadas** cuya fecha programada cae en el periodo | ≥ 95 % |
| Órdenes a tiempo | Órdenes terminadas con fecha real ≤ programada ÷ órdenes terminadas × 100 | ≥ 85 % |
| Productividad | Unidades producidas ÷ horas hombre (mismas órdenes) | ≥ 17 u/h |
| Rotación de terminados | Costo de las salidas de PT en el periodo, a costo estándar ÷ ((valor de PT el día antes del inicio + valor de PT al final) ÷ 2) | Referencia |
| Productos bajo mínimo | Productos con stock al final del periodo < stock mínimo | 0 |
| Pendientes al corte (31/03/2026) | Tareas vencidas sin completar; OC emitidas; OC emitidas con fecha prevista pasada; solicitudes pendientes; órdenes de producción no terminadas con fecha programada pasada | 0 |

## Valores esperados con los datos de ejemplo

| Periodo | Ingresos | Gastos | Resultado | Ejec. presup. | Cumplim. | Eficiencia | A tiempo | u/h | Rotación | Bajo mín. |
|---|---|---|---|---|---|---|---|---|---|---|
| Enero | 75 108,50 | 69 300,51 | 5 807,99 | 101,6 % | 81,8 % | 98,3 % | 66,7 % | 17,73 | 5,63 | 0 |
| Febrero | 72 655,50 | 70 641,62 | 2 013,88 | 103,6 % | 54,5 % | 94,4 % | 75,0 % | 17,58 | 4,96 | 0 |
| Marzo | 73 795,00 | 71 840,35 | 1 954,65 | 105,3 % | 63,6 % | 92,6 % | 72,7 % | 17,45 | 5,75 | 1 |
| **Trimestre** | **221 559,00** | **211 782,48** | **9 776,52** | **103,5 %** | **66,7 %** | **95,1 %** | **71,4 %** | **17,59** | **19,25** | **1** |

Pendientes al corte:

- 2 tareas vencidas;
- 2 OC pendientes, 1 de ellas atrasada;
- 2 solicitudes por aprobar;
- 1 orden de producción retrasada.

Fuente: `data/kpis_esperados.json`.

> La rotación del trimestre (19,25) es mayor que la de cada mes porque el costo de lo vendido se acumula en los tres meses, mientras que el inventario promedio es parecido. Es lo esperado.

## Cómo leerlos (lectura de la demo)

- **La empresa gana poco y gasta más de lo previsto.**
  - El resultado del trimestre es positivo (S/ 9 776,52; margen del 4,4 %).
  - Pero el gasto superó el presupuesto en los tres meses.
  - En marzo pesan la energía y el mantenimiento.
- **El cumplimiento administrativo es el punto débil (66,7 %).** Hay tareas que se cierran tarde, sobre todo en febrero.
- **La producción cumple en cantidad (95,1 %) pero no en fecha (71,4 % a tiempo).**
