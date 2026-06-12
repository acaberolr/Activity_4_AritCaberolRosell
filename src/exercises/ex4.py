"""
Exercici 4 de la PAC4.

"""

import pandas as pd
import matplotlib.pyplot as plt
from src import config

def FTR(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el nombre de partits  que han guanyat els locals, 
    que han guanyat els visitants, o que han empatat.

    Arguments:
          data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
          pd.DataFrame: DataFrame amb el nombre de partits per cada resultat 
          "Home win", "Away win" i "Draw".

    """
    # Calculem el nombre de partits corresponent a cada resultat final.
    ftr = (
        data["FTR"]
        .value_counts()
        .reindex(["H", "A", "D"])
        .rename(index={"H": "Home win", "A": "Away win", "D": "Draw"})
        .to_frame(name="NumMatches")
    )

    return ftr

def plot_ftr(ftr: pd.DataFrame) -> None:
    """
    Representa el nombre de partits segons el resultat final.

    Arguments:
          ftr (pd.DataFrame): DataFrame amb els resultats finals.

    Retorna:
          None
    """
    # Creem la figura
    plt.figure(figsize=(10, 6))

    # Generem el gràfic de barres
    plt.bar(ftr.index, ftr["NumMatches"])

    # Afegim el títol i les etiquetes dels eixos
    plt.title("Nombre de partits segons el resultat final")
    plt.xlabel("Resultat final")
    plt.ylabel("Nombre de partits")

    # Ajustem els marges
    plt.tight_layout()
    # Desem la gràfica en format PNG
    filename = (
            f"{config.IMG_DIR}/grafica_barplot_nombre_partits_resultat_"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()
  
