"""
p02_verificar.py · Comprueba que la web calcula lo mismo que Python.

1. Abre web/verificar.html con Microsoft Edge en modo sin ventana (headless).
2. Lee los indicadores que calculó JavaScript y el resultado de las pruebas.
3. Los compara con data/kpis_esperados.json (calculados por p01_datos.py).

Uso:  python scripts/p02_verificar.py
No necesita internet ni librerías externas.
"""
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAGINA = RAIZ / "web" / "verificar.html"
ESPERADOS = json.loads((RAIZ / "data" / "kpis_esperados.json").read_text(encoding="utf-8"))
EDGE = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]


def leer_pagina():
    edge = next((e for e in EDGE if e.exists()), None)
    if not edge:
        sys.exit("No se encontró Microsoft Edge. Abre web/verificar.html a mano y revisa el resultado.")
    with tempfile.TemporaryDirectory() as perfil:
        for _ in range(3):  # Edge a veces tarda en arrancar: se reintenta
            try:
                r = subprocess.run([str(edge), "--headless=new", "--disable-gpu", f"--user-data-dir={perfil}",
                                    "--virtual-time-budget=5000", "--dump-dom", PAGINA.as_uri()],
                                   capture_output=True, text=True, encoding="utf-8", timeout=90)
                if 'id="kpis"' in r.stdout:
                    return r.stdout
            except subprocess.TimeoutExpired:
                pass
    sys.exit("Edge no devolvió la página.")


def main():
    dom = leer_pagina()
    kpis = json.loads(html.unescape(re.search(r'<pre id="kpis">(.*?)</pre>', dom, re.S).group(1)))
    errores = 0
    for periodo, esperado in ESPERADOS.items():
        for campo, valor in esperado.items():
            web = kpis.get(periodo, {}).get(campo)
            ok = web is not None and abs(web - valor) <= 0.011
            if not ok:
                errores += 1
                print(f"  DIFERENCIA {periodo}.{campo}: Python {valor} · web {web}")
    total = sum(len(v) for v in ESPERADOS.values())
    print(f"Indicadores: {total - errores} de {total} coinciden entre Python y la web.")

    m = re.search(r"data-total=[\"']?(\d+)[\"']? data-fallas=[\"']?(\d+)", dom)
    pt, pf = int(m.group(1)), int(m.group(2))
    for linea in re.findall(r'<li><span class="mal">FALLA</span>(.*?)</li>', dom):
        print("  FALLA:", html.unescape(re.sub("<[^>]+>", "", linea)).strip())
    print(f"Pruebas de reglas: {pt - pf} de {pt} correctas.")
    sys.exit(1 if errores or pf else 0)


if __name__ == "__main__":
    main()
