"""
Exercici 2 de la PAC4.

"""

import pandas as pd
import matplotlib.pyplot as plt
from src import config

def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el nombre total de partits jugats per cada equip i per cada any.

    Arguments:
        data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
        pd.DataFrame: DataFrame amb les columnes "Team", "Year" i "TotalMatches".

    """

    # Convertim la columna Date a format data i extraiem l'any
    data["Year"] = pd.to_datetime(data["Date"], dayfirst=True).dt.year

    # Creem un DataFrame amb els equips que juguen com a locals
    home = data[["Year", "HomeTeam"]].rename(columns={"HomeTeam": "Team"})

    # Creem un DataFrame amb els equips que juguen com a visitants
    away = data[["Year", "AwayTeam"]].rename(columns={"AwayTeam": "Team"})

    # Unim locals i visitants, agrupem per equip i any i comptem el nombre de partits jugats
    matches_team_total = (
          pd.concat([home, away])
          .groupby(["Team", "Year"])
          .size()
          .reset_index(name="TotalMatches")
      )

    print("\n Equips de primera divisió")
    # Nombre màxim de partits
    max_matches = matches_team_total["TotalMatches"].max()

    # Mostrem els equips amb aquest nombre màxim que son els de primera divisió
    print(matches_team_total[matches_team_total["TotalMatches"] == max_matches])


    return matches_team_total

def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:
    """
    Representa el nombre total de partits jugats per cada equip.

    Arguments:
        matches_team_total (pd.DataFrame): DataFrame amb les columnes 
        "Team", "Year" i "TotalMatches".

    Retorna:
        None
    """
    # Agrupem per equip i sumem tots els partits de tots els anys
    matches_by_team = (
          matches_team_total
          .groupby("Team")["TotalMatches"]
          .sum()
          .sort_values(ascending=False)
          .reset_index()
      )

    plt.figure(figsize=(10, 6))

    # Generem el gràfic de barres.
    plt.bar(matches_by_team["Team"], matches_by_team["TotalMatches"])

    # Afegim el títol i les etiquetes dels eixos
    plt.title("Nombre total de partits per equip")
    plt.xlabel("Equips")
    plt.ylabel("Número total de partits")

    # Girem els noms dels equips
    plt.xticks(rotation=90)

    # Ajustem els marges
    plt.tight_layout()
    # Desem la gràfica en format PNG
    filename = (
            f"{config.IMG_DIR}/grafica_barplot_nombre_total_partits_equip_"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()
