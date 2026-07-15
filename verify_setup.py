"""AnisoScout environment check. Run: python verify_setup.py"""
import importlib, sys

print(f"Python: {sys.version.split()[0]}")
assert sys.version_info[:2] == (3, 12), "Expected Python 3.12!"

pkgs = ["numpy", "pandas", "sklearn", "lightgbm", "mapie", "shap",
        "pymatgen", "matminer", "spglib", "jarvis", "mp_api", "ase",
        "matplotlib", "plotly", "streamlit", "pytest", "dotenv"]
fails = 0
for p in pkgs:
    try:
        m = importlib.import_module(p)
        print(f"  OK   {p} {getattr(m, '__version__', '')}")
    except Exception as e:
        fails += 1
        print(f"  FAIL {p}: {e}")

import os
from dotenv import load_dotenv
load_dotenv()
if os.getenv("MP_API_KEY"):
    from mp_api.client import MPRester
    with MPRester(os.getenv("MP_API_KEY")) as mpr:
        d = mpr.materials.summary.search(material_ids=["mp-149"], fields=["formula_pretty"])
        print(f"  OK   Materials Project API (mp-149 = {d[0].formula_pretty})")
else:
    print("  SKIP Materials Project (no MP_API_KEY in .env)")

print("\nALL CLEAR — environment ready." if fails == 0 else f"\n{fails} failures — fix before proceeding.")