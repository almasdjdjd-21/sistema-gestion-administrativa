# Sistema de Gestión Administrativa y Operativa

**Proyecto MARTSA 04** · Emir Martinez Sanchez

> Proyecto demostrativo desarrollado con una empresa ficticia y datos simulados con fines educativos y de demostración profesional.

**Ver en vivo:** https://almasdjdjd-21.github.io/proyectos/sistema-gestion/ · Portafolio: https://almasdjdjd-21.github.io

![Panel general del sistema](docs/capturas/panel.png)

Es un sistema web para una empresa agroindustrial **ficticia** de Piura, **Mango Norte S.A.C.**, que procesa y vende pulpa, mermelada y mango deshidratado. Reúne en un solo lugar el trabajo de seis áreas: administración, finanzas, compras, almacén, producción e indicadores.

No es solo un tablero para mirar. Tiene registros, formularios con validación y acciones que se conectan entre sí. Por ejemplo, al **recibir una orden de compra** el sistema hace tres cosas a la vez:

- da entrada al almacén;
- registra el gasto en finanzas;
- archiva la factura en documentos.

## Objetivos

1. Mostrar cómo se ordena la información de una empresa pequeña: quién hace qué, cuándo vence y en qué estado está.
2. Conectar las áreas, para que un registro en Compras se vea en Almacén y en Finanzas sin escribirlo dos veces.
3. Calcular indicadores con fórmulas a la vista y comprobadas: cumplimiento, gasto vs presupuesto, eficiencia, productividad y rotación.
4. Preparar reportes listos para Excel o PDF.

## Módulos

| N.º | Módulo | Qué se puede hacer |
|---|---|---|
| 01 | Panel | Indicadores del periodo, alertas al corte, próximos vencimientos y existencias |
| 02 | Administración | Tareas con responsable, vencimiento y estado; registro de documentos; carga por responsable |
| 03 | Finanzas | Ingresos y gastos clasificados, presupuesto vs real, resumen mensual, controles antes del cierre |
| 04 | Compras | Solicitud → aprobación → orden de compra → recepción; seguimiento de atrasos; proveedores |
| 05 | Almacén | Existencias con alertas de stock mínimo, kárdex, historial y ajustes con validación de stock |
| 06 | Operaciones | Órdenes de producción, registro de lo producido con consumo de insumos según receta, retrasos |
| 07 | Indicadores | 9 indicadores con meta, fórmula y cálculo; comparativo por mes |
| 08 | Reportes | Administrativo, financiero, inventarios, operativo y resumen mensual en CSV o PDF; bitácora de cambios |

Detalle de cada módulo: [docs/modulos.md](docs/modulos.md).

## Cómo abrirlo en tu computadora

No hace falta instalar nada.

1. Abre la carpeta `web/`.
2. Haz doble clic en **`index.html`**. Se abre en el navegador (Edge, Chrome o Firefox).

Notas:

- Funciona sin internet. Sin conexión solo cambia la letra, porque no se descarga la fuente IBM Plex Mono.
- Los cambios que hagas (tareas, compras, producción…) se guardan **solo en ese navegador** (localStorage). Para volver a los datos originales, pulsa **«Restablecer datos de ejemplo»** en el menú.
- Para no perder tus cambios o pasarlos a otra computadora, usa **«↓ Guardar copia»**: descarga un archivo `.json`. Con **«↑ Cargar copia»** lo vuelves a cargar.
- Los registros no se borran: una tarea abierta se puede **editar**, y un gasto o ingreso, una orden de compra emitida o una orden de producción sin terminar se pueden **anular con un motivo**. Lo anulado deja de contar en los indicadores, pero sigue a la vista y queda en la bitácora.

### Volver a generar los datos y comprobar los cálculos

Necesita Python 3, sin librerías externas.

```
python scripts/p01_datos.py      # crea data/*.json y web/js/datos.js (semilla fija: siempre los mismos datos)
python scripts/p02_verificar.py  # abre web/verificar.html con Edge y compara la web con Python
```

Resultado actual de la verificación:

- **61 de 61 indicadores coinciden** entre Python y la web.
- **26 de 26 pruebas de reglas** del negocio pasan.

## Lo que este sistema NO es (límites honestos)

- **No es una base de datos compartida.** GitHub Pages solo sirve archivos; no guarda nada en un servidor. Si dos personas abren la página, cada una ve sus propios datos, guardados en su navegador. Si se borran los datos del navegador, se pierden los cambios.
- **No tiene usuarios ni contraseñas.** Cualquiera que abra la página puede hacer cambios, pero solo en su propio navegador.
- **No reemplaza un sistema contable.** La «preparación de cierre» ordena lo que falta revisar; no lleva libros oficiales ni calcula impuestos.
- **Datos simulados.** La empresa, los trabajadores, los proveedores y los clientes son ficticios. Los montos son verosímiles, pero no son de una empresa real.

Para pasar a varios usuarios con datos compartidos, hace falta un servidor con base de datos. Las opciones están en la [hoja de ruta](docs/hoja-de-ruta.md).

## Tecnología

- HTML, CSS y JavaScript puros. Sin frameworks, sin dependencias y sin servicios pagados.
- Los scripts se cargan de forma clásica, sin módulos ES, para que funcione abriendo el archivo directamente.
- Gráficos en SVG dibujados a mano.
- CSV con separador `;` y codificación UTF-8 con BOM, para que Excel en español lo abra bien.
- Python 3 (solo biblioteca estándar) para generar los datos y verificar.

## Estructura

```
Sistema Gestion Administrativa/
├── README.md
├── data/                    tablas en JSON + kpis_esperados.json
├── docs/
│   ├── modulos.md           funciones y datos de cada módulo
│   ├── modelo-de-datos.md   tablas, campos y relaciones
│   ├── indicadores.md       fórmulas y valores esperados
│   ├── hoja-de-ruta.md      9 etapas, dependencias y prioridades
│   └── estado.md            qué está hecho, qué es demo y qué falta
├── scripts/
│   ├── p01_datos.py         genera los datos simulados
│   └── p02_verificar.py     compara la web con Python
└── web/
    ├── index.html           el sistema
    ├── verificar.html       página de pruebas automáticas
    ├── css/app.css
    └── js/
        ├── datos.js         datos de ejemplo (generado)
        ├── calculos.js      fórmulas (funciones puras)
        ├── estado.js        datos, guardado local y reglas del negocio
        ├── ui.js            tablas, formularios, gráficos, CSV
        ├── app.js           menú y selector de periodo
        └── modulos/         un archivo por módulo
```
