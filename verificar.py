"""Comprueba el cálculo que se ejecuta en el cuaderno de Colab."""
import json
from pathlib import Path

raiz = Path(__file__).resolve().parent
cuaderno = json.loads((raiz / "cuaderno.ipynb").read_text(encoding="utf-8"))
celdas = {celda["id"]: "".join(celda["source"]) for celda in cuaderno["cells"]}
fuente = (raiz / "causal.py").read_text(encoding="utf-8")
if fuente != celdas["metodo"]:
    raise ValueError("El código del cuaderno difiere de causal.py.")

entorno = {}
exec(compile(fuente, "causal.py", "exec"), entorno)
exec(compile(celdas["comprobaciones"], "comprobaciones", "exec"), entorno)
compile(celdas["grafico"], "grafico", "exec")
print("Comprobaciones superadas.")
