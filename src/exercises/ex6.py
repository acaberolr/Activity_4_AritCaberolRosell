"""
Exercici 6 de la PAC4.

"""

import pandas as pd
import matplotlib.pyplot as plt
from src import config

def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:
    """
    Calcula el total de gols marcats per cada equip com a local, com a visitant i en total.

    Arguments:
        data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
        tuple[int, int, int]: Tupla amb home_goals, away_goals i total_goals 

    """

    # Sumem tots els gols marcats pels equips locals
    home_goals = int(data["FTHG"].sum())

    # Sumem tots els gols marcats pels equips visitants
    away_goals = int(data["FTAG"].sum())

    # Calculem el total global de gols
    total_goals = home_goals + away_goals

    return home_goals, away_goals, total_goals

def fun_total_goals_by_team(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula el total de gols marcats per cada equip com a local, com a visitant i en total.

    Arguments:
        data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
        tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]: 
        Tupla amb tres DataFrames home_goals_by_team, away_goals_by_team i total_goals_by_team.

    """

    # Calculem els gols marcats per cada equip quan juga com a local
    home_goals_by_team = ( 
        data.groupby("HomeTeam")["FTHG"]
        .sum()
        .reset_index()
        .rename(columns={"HomeTeam": "Team", "FTHG": "HomeGoals"})
    )

    # Calculem els gols marcats per cada equip quan juga com a visitant
    away_goals_by_team = (
        data
        .groupby("AwayTeam")["FTAG"]
        .sum()
        .reset_index()
        .rename(columns={"AwayTeam": "Team", "FTAG": "AwayGoals"})
    )

    # Unim els gols locals i visitants en un únic DataFrame
    total_goals_by_team = pd.merge(home_goals_by_team, away_goals_by_team, on="Team", how="outer")

    # Substituïm possibles valors NaN per 0
    total_goals_by_team = total_goals_by_team.fillna(0)

    # Calculem els gols totals de cada equip
    total_goals_by_team["TotalGoals"] = total_goals_by_team["HomeGoals"] + total_goals_by_team["AwayGoals"]

    # Ordenem els equips de més gols a menys gols
    total_goals_by_team = total_goals_by_team.sort_values(by="TotalGoals", ascending=False)

    return home_goals_by_team, away_goals_by_team, total_goals_by_team

def fun_summary_1996_2025(
    total_points_by_team: pd.DataFrame,
    home_goals_by_team: pd.DataFrame,
    away_goals_by_team: pd.DataFrame,
    total_goals_by_team: pd.DataFrame,
) -> pd.DataFrame:
    """
    Crea un dataframe resum amb els punts totals i els gols totals per equip entre 1996 i 2025.

    Arguments:
        total_points_by_team (pd.DataFrame): DataFrame amb els punts totals per equip.
        home_goals_by_team (pd.DataFrame): DataFrame amb els gols com a local.
        away_goals_by_team (pd.DataFrame): DataFrame amb els gols com a visitant.
        total_goals_by_team (pd.DataFrame): DataFrame amb els gols totals.

    Retorna:
        pd.DataFrame: DataFrame resum amb els punts totals, 
        gols locals,vgols visitants i gols totals per equip.
    """

    # Seleccionem les columnes necessàries de cada DataFrame
    total_points = total_points_by_team[["Team", "TotalPoints"]]
    home_goals = home_goals_by_team[["Team", "HomeGoals"]]
    away_goals = away_goals_by_team[["Team", "AwayGoals"]]
    total_goals = total_goals_by_team[["Team", "TotalGoals"]]

    # Posem l'index com Team per a poder concatenar per equip
    total_points = total_points.set_index("Team")
    home_goals = home_goals.set_index("Team")
    away_goals = away_goals.set_index("Team")
    total_goals = total_goals.set_index("Team")

    # Concatenem els quatre DataFrames per columnes.
    summary_1996_2025 = pd.concat([ total_points, home_goals, away_goals, total_goals], axis=1).reset_index().sort_values(by="TotalPoints", ascending=False)

    # Substituïm possibles valors buits per 0.
    summary_1996_2025 = summary_1996_2025.fillna(0)

    return summary_1996_2025

def podium(summary_1996_2025: pd.DataFrame) -> None:
    """
    Crea una gràfica de pòdium amb els tres primers equips de la classificació.

    Arguments:
          summary_1996_2025 (pd.DataFrame): DataFrame amb el número de punts, gols locals, visitants i totals.

    Retorna:
          None
    """

    # Seleccionem els tres primers equips
    top3 = summary_1996_2025.head(3)

    # Reordenem els equips per representar-los en forma de pòdium
    podium_teams = [ top3.iloc[1]["Team"], top3.iloc[0]["Team"], top3.iloc[2]["Team"]]

    # Agafem els punts corresponents a aquests equips
    podium_points = [ top3.iloc[1]["TotalPoints"], top3.iloc[0]["TotalPoints"], top3.iloc[2]["TotalPoints"]]

    # Definim les posicions de les barres
    positions = [0, 1, 2]

    # Definim colors diferents per cada posició del pòdium
    colors = ["silver", "gold", "peru"]

    # Creem la figura
    plt.figure(figsize=(10, 6))

    # Creem el diagrama de barres.
    plt.bar( positions, podium_points, color=colors, width=0.7)

    # Afegim el nom de l'equip sobre cada barra.
    for position, points, team in zip(positions, podium_points, podium_teams):
        plt.text( position, points, team, ha="center", fontsize=11, fontweight="bold" )

    # Afegim el títol de la gràfica
    plt.title("Pòdium de la classificació")

    # Eliminem els eixos
    plt.axis("off")

    # Ajustem els marges
    plt.tight_layout()
    # Desem la gràfica en format PNG

    filename = (
            f"{config.IMG_DIR}/grafica_barplot_podium_classificacio_"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()
