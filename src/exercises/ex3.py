"""
Exercici 3 de la PAC4.

"""

import pandas as pd
import matplotlib.pyplot as plt
from src import config

def goals_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la distribució de gols marcats pels equips locals i visitants.

    Arguments:
          data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
          tuple[pd.DataFrame, pd.DataFrame]: Dos DataFrames: distr_goals_home i distr_goals_away.

    """

    # Comptem quants partits hi ha per cada número de gols locals
    distr_goals_home = (
          data["FTHG"]
          .value_counts()
          .sort_index()
          .to_frame(name="NumMatches")
          .rename_axis("Goals")
      )

    # Comptem quants partits hi ha per cada número de gols visitants
    distr_goals_away = (
        data["FTAG"]
        .value_counts()
        .sort_index()
        .to_frame(name="NumMatches")
        .rename_axis("Goals")
      )

    return distr_goals_home, distr_goals_away

def plot_goals_ditribution(distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame) -> None:
    """
    Representa en una sola gràfica el nombre de gols locals i visitants per partits.

    Arguments:
          distr_goals_home (pd.DataFrame): DataFrame amb el nombre de gols locals.
          distr_goals_away (pd.DataFrame): DataFrame amb el nombre de gols visitants.

    Retorna:
          None
    """

    # Creem la gràfica
    plt.figure(figsize=(10, 6))

    #Generem el gràfic per als gols locals
    plt.plot( distr_goals_home.index, distr_goals_home["NumMatches"], label="Gols locals")

    #Generem el gràfic per als gols visitants
    plt.plot( distr_goals_away.index, distr_goals_away["NumMatches"], label="Gols visitants")

    # Afegim el títol i les etiquetes dels eixos
    plt.title("Gols locals i visitants")
    plt.xlabel("Número de gols")
    plt.ylabel("Número de partits")
    plt.legend()
    # Desem la gràfica en format PNG
    filename = (
            f"{config.IMG_DIR}/grafica_lineal_gols_local_visitant_"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()
