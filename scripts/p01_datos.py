"""Paso 1: genera los datos simulados del sistema (enero a marzo de 2026).

Empresa ficticia: Mango Norte S.A.C., procesadora de mango en Piura.
Todos los nombres, cifras, proveedores, clientes y operaciones son inventados.

Salidas:
  data/*.json            una tabla por archivo (para revisar o llevar a Excel)
  data/kpis_esperados.json  indicadores calculados aquí, para verificar los de la web
  web/js/datos.js        los mismos datos para la página (funciona sin servidor)

Uso: python scripts/p01_datos.py
"""
import json
import random
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
WEB_JS = RAIZ / "web" / "js"

random.seed(2026)  # misma semilla = mismos datos cada vez

INICIO, CORTE = date(2026, 1, 1), date(2026, 3, 31)
MESES = {1: "Enero", 2: "Febrero", 3: "Marzo"}


def d(x):
    return x.isoformat()


# ---------------------------------------------------------------------------
# 1. Catálogos
# ---------------------------------------------------------------------------
EMPRESA = {
    "nombre": "Mango Norte S.A.C.",
    "nota": "Empresa ficticia",
    "ruc": "20000000004",
    "ciudad": "Piura, Perú",
    "actividad": "Procesamiento y venta de productos de mango",
    "fecha_corte": d(CORTE),
    "periodo": "Enero a marzo de 2026",
}

TRABAJADORES = [
    ("T01", "Lucía Ramos", "Gerente general", "Gerencia"),
    ("T02", "Carlos Vílchez", "Jefe de administración", "Administración"),
    ("T03", "María Chunga", "Asistente administrativa", "Administración"),
    ("T04", "Jorge Sosa", "Analista de finanzas", "Finanzas"),
    ("T05", "Rosa Querevalú", "Asistente de compras", "Compras"),
    ("T06", "Luis Eche", "Jefe de almacén", "Almacén"),
    ("T07", "Pedro Zapata", "Jefe de producción", "Producción"),
    ("T08", "Ana Ipanaqué", "Supervisora de planta", "Producción"),
    ("T09", "Diego Ruiz", "Asistente de calidad", "Calidad"),
    ("T10", "Karina Silva", "Ejecutiva de ventas", "Ventas"),
]
trabajadores = [dict(id=a, nombre=b, cargo=c, area=e) for a, b, c, e in TRABAJADORES]
POR_AREA = {}
for t in trabajadores:
    POR_AREA.setdefault(t["area"], []).append(t["id"])

# tipo MP = materia prima / insumo, PT = producto terminado. Costos y precios sin IGV.
PRODUCTOS = [
    ("MP01", "Mango Kent fresco", "MP", "kg", 2500, 1.20, None),
    ("MP02", "Azúcar rubia", "MP", "kg", 300, 3.20, None),
    ("MP03", "Ácido cítrico", "MP", "kg", 8, 9.50, None),
    ("MP04", "Frasco de vidrio 500 g", "MP", "unid", 600, 1.10, None),
    ("MP05", "Bolsa de empaque", "MP", "unid", 1200, 0.25, None),
    ("MP06", "Caja de cartón", "MP", "unid", 120, 1.80, None),
    ("PT01", "Pulpa de mango congelada 1 kg", "PT", "bolsa", 400, 4.20, 7.50),
    ("PT02", "Mermelada de mango 500 g", "PT", "frasco", 200, 5.10, 9.00),
    ("PT03", "Mango deshidratado 100 g", "PT", "bolsa", 150, 3.80, 7.00),
]
productos = [dict(id=a, nombre=b, tipo=c, unidad=u, stock_minimo=m, costo_unit=cu, precio_venta=pv)
             for a, b, c, u, m, cu, pv in PRODUCTOS]
PROD = {p["id"]: p for p in productos}

# Receta por unidad de producto terminado (consumo de insumos)
RECETAS = {
    "PT01": {"MP01": 1.6, "MP05": 1, "MP06": 1 / 20},
    "PT02": {"MP01": 0.45, "MP02": 0.25, "MP03": 0.002, "MP04": 1, "MP06": 1 / 12},
    "PT03": {"MP01": 1.0, "MP05": 1, "MP06": 1 / 50},
}
recetas = [dict(producto=pt, insumo=mp, cantidad=round(q, 4)) for pt, r in RECETAS.items() for mp, q in r.items()]

PROVEEDORES = [
    ("PR01", "Agrícola Valle del Chira S.A.C.", "Mango fresco", "Sullana", ["MP01"]),
    ("PR02", "Fundo Las Lomas E.I.R.L.", "Mango fresco", "Tambogrande", ["MP01"]),
    ("PR03", "Distribuidora Azucarera Norte S.A.C.", "Azúcar e insumos", "Chiclayo", ["MP02", "MP03"]),
    ("PR04", "Envases del Pacífico S.A.C.", "Envases y empaques", "Lima", ["MP04", "MP05"]),
    ("PR05", "Cartones Piura E.I.R.L.", "Cajas de cartón", "Piura", ["MP06"]),
]
proveedores = [dict(id=a, razon_social=b, rubro=c, ciudad=e, nota="Proveedor ficticio") for a, b, c, e, _ in PROVEEDORES]
PROV_DE = {}
for a, _, _, _, ps in PROVEEDORES:
    for p in ps:
        PROV_DE.setdefault(p, []).append(a)

CLIENTES = ["Supermercados del Norte (ficticio)", "Distribuidora La Costeña (ficticio)",
            "Minimarket San Miguel (ficticio)", "Exportadora Andes Fruit (ficticio)", "Bodegas Unidas Piura (ficticio)"]

# Presupuesto mensual por categoría (soles)
CATEGORIAS = [
    ("C01", "Ventas", "Ingreso", 80000),
    ("C02", "Compras de materia prima e insumos", "Gasto", 22000),
    ("C03", "Planilla", "Gasto", 28000),
    ("C04", "Energía eléctrica", "Gasto", 6000),
    ("C05", "Alquiler de planta", "Gasto", 4000),
    ("C06", "Transporte y fletes", "Gasto", 3500),
    ("C07", "Mantenimiento", "Gasto", 2000),
    ("C08", "Servicios y comunicaciones", "Gasto", 1200),
    ("C09", "Gastos administrativos", "Gasto", 1500),
]
categorias = [dict(id=a, nombre=b, tipo=c, presupuesto_mensual=m) for a, b, c, m in CATEGORIAS]
CAT = {c["nombre"]: c["id"] for c in categorias}

# ---------------------------------------------------------------------------
# 2. Simulación día a día: compras, producción, ventas, gastos
# ---------------------------------------------------------------------------
stock = {p["id"]: 0.0 for p in productos}
mov_alm, movimientos, documentos = [], [], []
solicitudes, ordenes, produccion = [], [], []
cont = {"MA": 0, "MV": 0, "DOC": 0, "SOL": 0, "OC": 0, "OP": 0, "FV": 0}


def nuevo(clave, ancho=4):
    cont[clave] += 1
    return f"{clave}-{cont[clave]:0{ancho}d}"


def almacen(fecha, prod, tipo, cant, ref, obs=""):
    cant = round(cant, 3)
    if cant <= 0:
        return
    if tipo == "Salida":
        assert stock[prod] + 1e-6 >= cant, (fecha, prod, stock[prod], cant)
        stock[prod] -= cant
    else:
        stock[prod] += cant
    mov_alm.append(dict(id=nuevo("MA"), fecha=d(fecha), producto=prod, tipo=tipo, cantidad=cant,
                        referencia=ref, observacion=obs))


def movimiento(fecha, tipo, cat, desc, monto, doc):
    movimientos.append(dict(id=nuevo("MV"), fecha=d(fecha), tipo=tipo, categoria=CAT[cat], descripcion=desc,
                            monto=round(monto, 2), documento=doc))


def documento(fecha, tipo, numero, area, resp, desc, estado):
    documentos.append(dict(id=nuevo("DOC"), tipo=tipo, numero=numero, fecha=d(fecha), area=area,
                           responsable=resp, descripcion=desc, estado=estado))


# Saldo inicial al 1 de enero
INICIAL = {"MP01": 4000, "MP02": 500, "MP03": 15, "MP04": 1500, "MP05": 3500, "MP06": 300,
           "PT01": 900, "PT02": 400, "PT03": 300}
for p, q in INICIAL.items():
    almacen(INICIO - timedelta(days=1), p, "Entrada", q, "Saldo inicial", "Inventario al 31 de diciembre de 2025")

# Compras: solicitud -> OC -> recepción (entrada + gasto + factura del proveedor)
plan_compras = []  # (fecha_solicitud, producto, cantidad)
dia = INICIO
while dia <= CORTE:
    if dia.weekday() == 0:                            # mango: cada lunes, lo de la semana
        plan_compras.append((dia, "MP01", random.choice([2900, 3000, 3200, 3300])))
    if dia.weekday() == 1 and dia.day <= 7:           # insumos: primer martes del mes
        plan_compras += [(dia, "MP02", 650), (dia, "MP03", 5), (dia, "MP04", 1500),
                         (dia, "MP05", 4000), (dia, "MP06", 650)]
    if dia.weekday() == 1 and 15 <= dia.day <= 21:    # reposición a mitad de mes
        plan_compras += [(dia, "MP04", 1200), (dia, "MP05", 3800)]
    dia += timedelta(days=1)

recepciones = {}  # fecha -> lista de OC a recibir
for fs, prod, cant in plan_compras:
    sol_id = nuevo("SOL")
    area = "Producción" if prod == "MP01" else "Almacén"
    sol = dict(id=sol_id, fecha=d(fs), area=area, solicitante=random.choice(POR_AREA[area]), producto=prod,
               cantidad=cant, motivo="Reposición para producción" if prod == "MP01" else "Reposición de stock",
               estado="Atendida")
    solicitudes.append(sol)
    foc = fs + timedelta(days=1)
    if foc > CORTE:
        sol["estado"] = "Aprobada"   # aprobada pero sin OC todavía
        continue
    prov = random.choice(PROV_DE[prod])
    precio = round(PROD[prod]["costo_unit"] * random.uniform(0.96, 1.06), 4)
    if prod in ("MP04", "MP05") and fs.month == 3:
        precio = round(PROD[prod]["costo_unit"] * 1.12, 4)  # alza de envases en marzo
    lead = 1 if prod == "MP01" else random.randint(3, 6)
    oc = dict(id=nuevo("OC"), solicitud=sol_id, fecha=d(foc), proveedor=prov, producto=prod, cantidad=cant,
              precio_unit=precio, total=round(cant * precio, 2), fecha_prevista=d(foc + timedelta(days=lead)),
              fecha_recepcion=None, estado="Emitida")
    ordenes.append(oc)
    real = foc + timedelta(days=lead + (random.choice([0, 0, 0, 1, 2]) if prod != "MP01" else 0))
    recepciones.setdefault(real, []).append(oc)

# Una OC de envases que el proveedor no entregó a tiempo (queda pendiente y retrasada al corte)
oc_tarde = next(o for o in reversed(ordenes) if o["producto"] == "MP04")
for f, lista in recepciones.items():
    if oc_tarde in lista:
        lista.remove(oc_tarde)

# Solicitudes extra con otros estados (para demostrar el flujo)
for fs, prod, cant, est, mot in [(date(2026, 3, 27), "MP02", 800, "Pendiente", "Pedido de temporada alta"),
                                 (date(2026, 3, 30), "MP06", 300, "Pendiente", "Cajas para exportación"),
                                 (date(2026, 2, 12), "MP03", 40, "Rechazada", "Duplicada: ya había stock"),
                                 (date(2026, 3, 25), "MP05", 4000, "Aprobada", "Reposición de stock")]:
    area = "Almacén"
    solicitudes.append(dict(id=nuevo("SOL"), fecha=d(fs), area=area, solicitante="T05" if est != "Pendiente" else "T06",
                            producto=prod, cantidad=cant, motivo=mot, estado=est))

# Producción: cada lunes se programan 3 órdenes (una por producto), se ejecutan entre lunes y viernes
PROG = {"PT01": 1500, "PT02": 600, "PT03": 400}
ordenes_prod = []
dia = INICIO
while dia <= CORTE:
    if dia.weekday() == 0:
        for i, pt in enumerate(PROG):
            fprog = dia + timedelta(days=2 + i)      # miércoles, jueves, viernes
            ordenes_prod.append((dia, fprog, pt, PROG[pt] + random.choice([-100, 0, 0, 100])))
    dia += timedelta(days=1)

ventas_plan = []
dia = INICIO
while dia <= CORTE:
    if dia.weekday() in (1, 3, 5):
        ventas_plan.append(dia)
    dia += timedelta(days=1)

gastos_fijos = []
for m in (1, 2, 3):
    fin = date(2026, m + 1, 1) - timedelta(days=1) if m < 12 else date(2026, 12, 31)
    energia = {1: 5850, 2: 6120, 3: 7480}[m]          # marzo: más horas de planta
    mant = {1: 1650, 2: 1900, 3: 3250}[m]             # marzo: reparación de la despulpadora
    gastos_fijos += [
        (date(2026, m, 5), "Alquiler de planta", f"Alquiler de planta {MESES[m].lower()}", 4000, "Contrato"),
        (date(2026, m, 12), "Servicios y comunicaciones", "Internet, telefonía y agua", 1180 + 20 * m, "Recibo"),
        (date(2026, m, 18), "Energía eléctrica", f"Energía eléctrica {MESES[m].lower()}", energia, "Recibo"),
        (date(2026, m, 20), "Mantenimiento", "Mantenimiento de equipos de planta", mant, "Factura"),
        (date(2026, m, 22), "Gastos administrativos", "Útiles, trámites y gastos de oficina", 1320 + 60 * m, "Boleta"),
        (fin, "Planilla", f"Planilla de {MESES[m].lower()}", 28000 if m < 3 else 29400, "Planilla"),
    ]

eventos = sorted({x for x in recepciones} | {x[1] for x in ordenes_prod} | set(ventas_plan)
                 | {g[0] for g in gastos_fijos})

for hoy in eventos:
    # 1) recepciones de compras
    for oc in recepciones.get(hoy, []):
        if hoy > CORTE:
            continue
        oc["fecha_recepcion"], oc["estado"] = d(hoy), "Recibida"
        almacen(hoy, oc["producto"], "Entrada", oc["cantidad"], oc["id"], "Recepción de compra")
        nfac = f"F{random.randint(1, 9):03d}-{random.randint(1000, 9999)}"
        movimiento(hoy, "Gasto", "Compras de materia prima e insumos",
                   f"Compra {PROD[oc['producto']]['nombre'].lower()} · {oc['id']}", oc["total"], nfac)
        documento(hoy, "Factura de compra", nfac, "Compras", "T05",
                  f"Factura de {next(p['razon_social'] for p in proveedores if p['id'] == oc['proveedor'])}",
                  "Archivado" if hoy < date(2026, 3, 24) else "En revisión")
    # 2) producción programada para hoy
    for fcre, fprog, pt, cant in [o for o in ordenes_prod if o[1] == hoy]:
        op_id = nuevo("OP", 3)
        resp = random.choice(POR_AREA["Producción"])
        op = dict(id=op_id, fecha_creacion=d(fcre), fecha_programada=d(fprog), producto=pt, responsable=resp,
                  cantidad_programada=cant, cantidad_producida=0, horas_hombre=0, fecha_real=None, estado="Programada")
        produccion.append(op)
        retraso = random.choice([0, 0, 0, 0, 0, 1, 2])
        freal = fprog + timedelta(days=retraso)
        if fprog > date(2026, 3, 27):       # la última semana queda en curso
            op["estado"] = "En proceso" if fprog <= CORTE else "Programada"
            continue
        if fprog == date(2026, 3, 26):      # una orden atrasada sin terminar al corte
            op["estado"] = "En proceso"
            continue
        if freal > CORTE:
            op["estado"] = "En proceso"
            continue
        real = round(cant * random.uniform(0.88, 1.03))
        # no producir más de lo que alcanzan los insumos
        for mp, q in RECETAS[pt].items():
            real = min(real, int(stock[mp] / q))
        if real <= 0:
            continue
        for mp, q in RECETAS[pt].items():
            almacen(freal, mp, "Salida", real * q, op_id, "Consumo de producción")
        almacen(freal, pt, "Entrada", real, op_id, "Ingreso de producción")
        op.update(cantidad_producida=real, horas_hombre=round(real / {"PT01": 30, "PT02": 14, "PT03": 9}[pt]
                                                              * random.uniform(0.92, 1.10), 1),
                  fecha_real=d(freal), estado="Terminada")
    # 3) ventas
    if hoy in ventas_plan:
        for pt in PROG:
            disponible = stock[pt] - PROD[pt]["stock_minimo"] * 0.5
            cant = min(round(PROG[pt] / 3 * random.uniform(0.75, 1.15)), int(disponible))
            if cant < 20:
                continue
            nf = f"F001-{nuevo('FV', 5)[3:]}"
            almacen(hoy, pt, "Salida", cant, nf, "Venta")
            cliente = random.choice(CLIENTES)
            movimiento(hoy, "Ingreso", "Ventas", f"Venta {PROD[pt]['nombre'].lower()} · {cliente}",
                       cant * PROD[pt]["precio_venta"], nf)
            documento(hoy, "Factura de venta", nf, "Ventas", "T10", f"Venta a {cliente}",
                      "Archivado" if hoy < date(2026, 3, 24) else "Registrado")
    # 4) gastos fijos y fletes
    for fg, cat, desc, monto, tdoc in [g for g in gastos_fijos if g[0] == hoy]:
        ndoc = f"{tdoc[:3].upper()}-{hoy.month:02d}{random.randint(100, 999)}"
        movimiento(hoy, "Gasto", cat, desc, monto, ndoc if tdoc != "Planilla" else f"PLA-2026-{hoy.month:02d}")
        if tdoc in ("Factura", "Recibo", "Contrato"):
            documento(hoy, tdoc if tdoc != "Contrato" else "Contrato", ndoc, "Administración", "T03", desc,
                      "Archivado" if hoy < date(2026, 3, 24) else "En revisión")
    if hoy.weekday() == 5 and hoy in ventas_plan:   # flete semanal de reparto
        movimiento(hoy, "Gasto", "Transporte y fletes", "Flete de reparto semanal", random.choice([780, 820, 860, 910]),
                   f"GR-{hoy.month:02d}{hoy.day:02d}")

# Un gasto registrado sin comprobante (para el control de cierre)
movimiento(date(2026, 3, 28), "Gasto", "Gastos administrativos", "Compra de útiles de limpieza (falta comprobante)",
           145.50, "")

# Informes de calidad semanales y documentos de gestión
dia = INICIO
while dia <= CORTE:
    if dia.weekday() == 4:
        documento(dia, "Informe de calidad", f"IC-{dia.isocalendar()[1]:02d}", "Calidad", "T09",
                  "Informe semanal de control de calidad y trazabilidad de lotes",
                  "Archivado" if dia < date(2026, 3, 20) else "En revisión")
    dia += timedelta(days=1)
for fch, tipo, num, area, resp, desc, est in [
    (date(2026, 1, 8), "Certificado", "CS-2026-01", "Calidad", "T09", "Renovación de certificado sanitario de planta", "Archivado"),
    (date(2026, 2, 3), "Contrato", "CT-2026-04", "Ventas", "T10", "Contrato de suministro con cliente mayorista", "Archivado"),
    (date(2026, 3, 30), "Informe", "IG-2026-03", "Gerencia", "T01", "Informe de gestión del primer trimestre", "Registrado"),
]:
    documento(fch, tipo, num, area, resp, desc, est)

# ---------------------------------------------------------------------------
# 3. Tareas administrativas (con algunas atrasadas)
# ---------------------------------------------------------------------------
tareas = []
PLANTILLA = [  # (día del mes, título, área, prioridad)
    (5, "Pagar alquiler de planta", "Administración", "Alta"),
    (8, "Conciliar cuenta bancaria del mes anterior", "Finanzas", "Alta"),
    (10, "Revisar facturas de proveedores del mes anterior", "Compras", "Media"),
    (12, "Declarar y pagar impuestos del mes anterior", "Finanzas", "Alta"),
    (15, "Inventario físico de almacén", "Almacén", "Media"),
    (18, "Mantenimiento preventivo de la despulpadora", "Producción", "Media"),
    (20, "Actualizar registro de trazabilidad de lotes", "Calidad", "Media"),
    (25, "Preparar informe mensual de producción", "Producción", "Media"),
    (27, "Archivar documentos del mes", "Administración", "Baja"),
    (28, "Revisar cuentas por cobrar de clientes", "Ventas", "Media"),
    (28, "Preparar planilla del mes", "Administración", "Alta"),
]
n = 0
for m in (1, 2, 3):
    for dia_m, tit, area, prio in PLANTILLA:
        n += 1
        venc = date(2026, m, dia_m)
        ini = venc - timedelta(days=random.choice([5, 7, 10]))
        resp = random.choice(POR_AREA[area])
        t = dict(id=f"TA-{n:03d}", titulo=f"{tit} ({MESES[m].lower()})", area=area, responsable=resp,
                 fecha_inicio=d(ini), fecha_vencimiento=d(venc), prioridad=prio, estado="Completada", fecha_cierre=None)
        atraso = random.choice([0, 0, 0, 0, -1, -2, 1, 3])   # negativo = antes; positivo = tarde
        cierre = venc + timedelta(days=atraso)
        if cierre > CORTE or (m == 3 and dia_m >= 25 and random.random() < 0.6):
            t["estado"] = "En proceso" if random.random() < 0.5 else "Pendiente"
        else:
            t["fecha_cierre"] = d(cierre)
        tareas.append(t)
# tareas de abril (aún no vencen)
for tit, area, venc in [("Pagar alquiler de planta (abril)", "Administración", date(2026, 4, 5)),
                        ("Conciliar cuenta bancaria de marzo", "Finanzas", date(2026, 4, 8)),
                        ("Cierre contable del primer trimestre", "Finanzas", date(2026, 4, 10))]:
    n += 1
    tareas.append(dict(id=f"TA-{n:03d}", titulo=tit, area=area, responsable=random.choice(POR_AREA[area]),
                       fecha_inicio=d(date(2026, 3, 30)), fecha_vencimiento=d(venc), prioridad="Alta",
                       estado="Pendiente", fecha_cierre=None))

# ---------------------------------------------------------------------------
# 4. Indicadores esperados (mismas fórmulas que web/js/calculos.js)
# ---------------------------------------------------------------------------
def en(fecha, ini, fin):
    return fecha is not None and ini <= fecha <= fin


def stock_a(fecha):
    s = {p["id"]: 0.0 for p in productos}
    for m in mov_alm:
        if m["fecha"] <= fecha:
            s[m["producto"]] += m["cantidad"] if m["tipo"] == "Entrada" else -m["cantidad"]
    return s


def valor_pt(s):
    return sum(s[p["id"]] * p["costo_unit"] for p in productos if p["tipo"] == "PT")


def kpis(ini, fin):
    ini, fin = d(ini), d(fin)
    nmes = len({m for m in (1, 2, 3) if ini <= d(date(2026, m, 1)) <= fin})
    ing = sum(x["monto"] for x in movimientos if x["tipo"] == "Ingreso" and en(x["fecha"], ini, fin))
    gas = sum(x["monto"] for x in movimientos if x["tipo"] == "Gasto" and en(x["fecha"], ini, fin))
    pres = sum(c["presupuesto_mensual"] for c in categorias if c["tipo"] == "Gasto") * nmes
    tv = [t for t in tareas if en(t["fecha_vencimiento"], ini, fin)]
    tok = [t for t in tv if t["estado"] == "Completada" and t["fecha_cierre"] <= t["fecha_vencimiento"]]
    term = [o for o in produccion if o["estado"] == "Terminada" and en(o["fecha_programada"], ini, fin)]
    prog = sum(o["cantidad_programada"] for o in term)
    prod = sum(o["cantidad_producida"] for o in term)
    hh = sum(o["horas_hombre"] for o in term)
    a_tiempo = [o for o in term if o["fecha_real"] <= o["fecha_programada"]]
    dia_antes = d(date.fromisoformat(ini) - timedelta(days=1))
    v_ini, v_fin = valor_pt(stock_a(dia_antes)), valor_pt(stock_a(fin))
    costo_sal = sum(m["cantidad"] * PROD[m["producto"]]["costo_unit"] for m in mov_alm
                    if m["tipo"] == "Salida" and PROD[m["producto"]]["tipo"] == "PT" and en(m["fecha"], ini, fin))
    prom = (v_ini + v_fin) / 2
    s_fin = stock_a(fin)
    return {
        "ingresos": round(ing, 2), "gastos": round(gas, 2), "resultado": round(ing - gas, 2),
        "presupuesto_gastos": pres, "ejecucion_presupuesto": round(gas / pres * 100, 1) if pres else 0,
        "tareas_periodo": len(tv), "tareas_a_tiempo": len(tok),
        "cumplimiento_actividades": round(len(tok) / len(tv) * 100, 1) if tv else 0,
        "ordenes_terminadas": len(term), "eficiencia_operativa": round(prod / prog * 100, 1) if prog else 0,
        "ordenes_a_tiempo": round(len(a_tiempo) / len(term) * 100, 1) if term else 0,
        "productividad": round(prod / hh, 2) if hh else 0,
        "rotacion_pt": round(costo_sal / prom, 2) if prom else 0,
        "productos_bajo_minimo": sum(1 for p in productos if s_fin[p["id"]] < p["stock_minimo"]),
    }


PERIODOS = {"2026-01": (date(2026, 1, 1), date(2026, 1, 31)), "2026-02": (date(2026, 2, 1), date(2026, 2, 28)),
            "2026-03": (date(2026, 3, 1), date(2026, 3, 31)), "T1": (date(2026, 1, 1), date(2026, 3, 31))}
esperados = {k: kpis(*v) for k, v in PERIODOS.items()}
corte = d(CORTE)
esperados["al_corte"] = {
    "tareas_vencidas": sum(1 for t in tareas if t["estado"] != "Completada" and t["fecha_vencimiento"] < corte),
    "oc_pendientes": sum(1 for o in ordenes if o["estado"] == "Emitida"),
    "oc_retrasadas": sum(1 for o in ordenes if o["estado"] == "Emitida" and o["fecha_prevista"] < corte),
    "solicitudes_pendientes": sum(1 for s in solicitudes if s["estado"] == "Pendiente"),
    "ordenes_retrasadas": sum(1 for o in produccion if o["estado"] != "Terminada" and o["fecha_programada"] < corte),
}

# ---------------------------------------------------------------------------
# 5. Guardar
# ---------------------------------------------------------------------------
TABLAS = dict(empresa=EMPRESA, trabajadores=trabajadores, productos=productos, recetas=recetas,
              proveedores=proveedores, categorias=categorias, documentos=documentos, tareas=tareas,
              movimientos=movimientos, solicitudes=solicitudes, ordenes_compra=ordenes,
              movimientos_almacen=mov_alm, produccion=produccion)
DATA.mkdir(exist_ok=True)
for k, v in TABLAS.items():
    (DATA / f"{k}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
(DATA / "kpis_esperados.json").write_text(json.dumps(esperados, ensure_ascii=False, indent=1), encoding="utf-8")
WEB_JS.mkdir(parents=True, exist_ok=True)
(WEB_JS / "datos.js").write_text(
    "// Archivo generado por scripts/p01_datos.py. No editar a mano.\n"
    "// Datos SIMULADOS de una empresa ficticia, solo para demostración.\n"
    "window.DATOS_SEMILLA = " + json.dumps(TABLAS, ensure_ascii=False) + ";\n", encoding="utf-8")

print({k: len(v) for k, v in TABLAS.items() if isinstance(v, list)})
print(json.dumps(esperados["T1"], ensure_ascii=False))
print(json.dumps(esperados["al_corte"], ensure_ascii=False))
print("Stock al corte:", {k: round(v, 1) for k, v in stock_a(corte).items()})
