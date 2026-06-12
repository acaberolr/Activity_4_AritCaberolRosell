"""
Configuració de variables globals
"""

from datetime import datetime
from pathlib import Path

NOM_ALUMNE = "Arit Caberol Rosell"
DATE_TIME = datetime.now().strftime('%Y%m%d_%H%M%S')
#Per a evitar problemes de rutes, depenent des d'on s'executi el codi,
#definim les rutes a partir de la ubicació real de /src.
BASE_DIR = Path(__file__).resolve().parent
FILE = BASE_DIR / "data" / "LaLiga_Matches.csv"
IMG_DIR = BASE_DIR / "img"
