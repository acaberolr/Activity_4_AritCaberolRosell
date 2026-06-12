"""
Exercici 1 de la PAC4.

"""

import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display
from src import config


def load_and_eda(file: str) -> pd.DataFrame:
    """
    Carrega el dataset de partits de LaLiga, elimina les columnes "HTHG", "HTAG", "HTR" 
    i mostra informació i estadístiques dels camps.

    Arguments:
                file (str): Ruta del fitxer CSV.

    Retorna:
                pd.DataFrame: DataFrame carregat i sense les columnes "HTHG", "HTAG", "HTR"

    """
    # Llegim el fitxer
    data = pd.read_csv(file)

    # Eliminem les columnes "HTHG", "HTAG", "HTR"
    data = data.drop(columns=["HTHG", "HTAG", "HTR"])

    print("\n Primers i últims valors")
    print(display(data))

    print("\n Informació del dataset")
    print(data.info())

    print("\n Estadístiques")
    print(data.describe())

    return data



def plot_home_away_goals(data: pd.DataFrame) -> None:
    """
    Representa la distribució de gols dels equips locals i visitants mitjançant 
    dos boxplots en una mateixa figura.

    Arguments:
                data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
                None
    """

    # Creem una figura amb dos gràfics
    fig, axes = plt.subplots(1, 2, figsize=(10, 6))

    # Primer boxplot distribució de gols marcats per l'equip local
    axes[0].boxplot(data["FTHG"])
    axes[0].set_title("Gols equip local")
    axes[0].set_ylabel("Gols")
    axes[0].set_xlabel("Local")

    # Segon boxplot distribució de gols marcats per l'equip visitant
    axes[1].boxplot(data["FTAG"])
    axes[1].set_title("Gols equip visitant")
    axes[1].set_ylabel("Gols")
    axes[1].set_xlabel("Visitant")

    # Afegim un títol general
    plt.suptitle("Distribució de gols: Local vs Visitant")

    # Ajustem els marges
    plt.tight_layout()

    # Desem la gràfica en format PNG
    filename = (
            f"{config.IMG_DIR}/grafica_boxplot_distribucio_gols_local_visitant"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()
