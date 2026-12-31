"""Tabla v2 (2026-12-31): la v1, que no se toca, más lo que da el descifrado de la época (imágenes 49-50). Solo para la edición: no sirve para probar nada contra ese descifrado."""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("v1", Path(__file__).with_name("tabla_v1.py")); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
A, NULOS, T = _m.A, _m.NULOS, dict(_m.T)
T.update({"13": "(la Reine Régente)", "18": "(le Roi de Naples)", "28": "(Don Carlos)", "53": "(l'Espagne)", "183": "(la Reine Régente)", "213": "le", "215": "les", "218": "ses"})
# 116 vale «s» en la cara (cinco sitios) y «q», como pide la regla, en la vuelta, renglón 6 («et qui auront»)
