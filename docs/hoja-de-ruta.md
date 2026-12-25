# Hoja de ruta

Fase 1 (esta entrega): sistema navegable con datos simulados, formularios validados, cálculos verificados y documentación.

Fase 2: las 9 etapas de abajo, con su dependencia y su prioridad.

## Límites de GitHub Pages (por qué el sistema guarda «solo en tu navegador»)

GitHub Pages publica **archivos estáticos**: HTML, CSS, JavaScript e imágenes.

- No ejecuta código en un servidor.
- No tiene base de datos.
- No puede recibir datos de un formulario y guardarlos para otras personas.

Por eso este sistema guarda los cambios en el **localStorage** del navegador. Esto tiene tres consecuencias:

- Sirve para **demostrar** cómo funciona: cada visitante puede probarlo sin dañar los datos de nadie.
- **No sirve para trabajar en equipo.** Lo que registra una persona no lo ve otra.
- Los datos se pierden si se borra el historial del navegador o se usa otro equipo.

Para un uso real con varios usuarios hace falta un servidor con base de datos (etapa 7).

## Etapas

| # | Etapa | Qué incluye | Depende de | Prioridad |
|---|---|---|---|---|
| 1 | Base y datos simulados | Estructura, modelo de datos, generador con semilla fija, documentación | — | ✅ Hecha |
| 2 | Interfaz y módulos con registros | 8 módulos, tablas con búsqueda y filtros, formularios con validación, reglas del negocio todo-o-nada | 1 | ✅ Hecha |
| 3 | Indicadores y verificación | Fórmulas en JS iguales a Python, página de pruebas, script que compara | 1, 2 | ✅ Hecha |
| 4 | Reportes y exportación | CSV para Excel, impresión y PDF, bitácora | 2 | ✅ Hecha (básica) |
| 5 | Edición y anulación de registros | Corregir un movimiento, anular una OC o un documento con motivo, sin borrar el historial | 2 | ✅ Hecha: editar tareas; anular movimientos, OC emitidas y órdenes de producción con motivo |
| 6 | Importar y exportar datos | Respaldo completo en JSON (descargar y cargar), importar movimientos desde una plantilla de Excel (CSV) | 2 | ✅ Respaldo JSON hecho · falta importar desde Excel |
| 7 | Servidor y base de datos compartida | Base de datos real (SQLite/PostgreSQL) y una API pequeña. Opciones gratuitas o de bajo costo: Supabase (PostgreSQL con API), Google Sheets + Apps Script, o un servidor propio en Python (Flask/FastAPI). Cambiar `estado.js` para que lea y escriba en la API | 5, 6 | Media |
| 8 | Usuarios, roles y auditoría | Inicio de sesión. Roles: Gerencia (ve todo), Administración, Compras, Almacén, Producción (cada uno edita lo suyo). Registro de quién cambió qué y cuándo | 7 | Media |
| 9 | Integración al portafolio | Copia estática de `web/` en el portafolio como proyecto 04, miniatura, tarjeta «Problema → Qué hice → Resultado», Notion y GitHub. Aprobada por Emir | 3, 4 | ✅ Hecha |

## Orden recomendado

1. **Etapas 5 y 6**: hechas (falta solo importar desde Excel).
2. **Etapas 7 y 8**: solo si se quiere convertir en una herramienta real de trabajo. Cambian el costo (puede dejar de ser gratis) y la seguridad: datos reales exigen contraseñas y copias de respaldo.

## Riesgos a cuidar

- **No mezclar datos reales con la demo publicada.** En la versión pública, todo debe seguir siendo ficticio.
- **Datos reales necesitan protección.** Si se usa con datos de una empresa real, hacen falta usuarios con contraseña y un servidor; localStorage no es seguro para eso.
- **Mantener el aviso de demostración** visible en todas las pantallas.
