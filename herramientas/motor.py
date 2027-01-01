#!/usr/bin/env python3
"""Baja el Python que corre en la página (Pyodide, sin librerías) a la carpeta que se le diga, y comprueba que es el que tiene que ser.

    python3 herramientas/motor.py _build/html/pyodide
"""
import hashlib, pathlib, re, sys, urllib.request
VERSION = re.search(r'VERSION = "([\d.]+)"', (pathlib.Path(__file__).resolve().parent.parent / "widgets/taller.mjs").read_text("utf-8"))[1]      # la misma que en el taller
HUELLAS = {"pyodide.mjs": "6f1d60f7bf529beb300f0f47983c921d3982363640ba20af0e38efdddbc66109",
           "pyodide.asm.mjs": "f7cdc8ece80678ceb712f8e65ebe6d3a83203a180c399865f49612a051693635",
           "pyodide.asm.wasm": "cc36e3cab04fdfc9a63ff13eb52eae2b911bf46c025cc7b281f394bd3de1d5e6",
           "python_stdlib.zip": "fa1957e5777068fc4f7437f96d860ae2fbe9c19732ba06c84e004ec16dd7dd7a",
           "pyodide-lock.json": "5dc2fc119108bc148c7457dc86e7675b5c87e1cafd420b9c34c1eaef7b36c010"}
sal = pathlib.Path(sys.argv[1]); sal.mkdir(parents=True, exist_ok=True)
for n, h in HUELLAS.items():
    d = urllib.request.urlopen(f"https://cdn.jsdelivr.net/pyodide/v{VERSION}/full/{n}", timeout=120).read()
    assert hashlib.sha256(d).hexdigest() == h, f"{n} no es el de siempre"
    (sal / n).write_bytes(d)
print("Pyodide", VERSION, "·", sum(f.stat().st_size for f in sal.iterdir()) // 2**20, "MB")
