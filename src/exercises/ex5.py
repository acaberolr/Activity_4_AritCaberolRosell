"""
Exercici 5 de la PAC4.

"""

import pandas as pd


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Afegeix al dataset els punts aconseguits per l'equip local i visitant en cada partit.

    Arguments:
        data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
        pd.DataFrame: DataFrame incorporant les columnes "points_home" i "points_away"
    """
    # Assignem els punts de l'equip local segons el resultat final
    data["points_home"] = data["FTR"].map({"H": 3, "A": 0, "D": 1})

    # Assignem els punts de l'equip visitant segons el resultat final
    data["points_away"] = data["FTR"].map({"H": 0, "A": 3, "D": 1})

    return data

def fun_total_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el total de punts acumulats per cada equip des de 1995.

    Arguments:
        data (pd.DataFrame): DataFrame amb les dades dels partits.

    Retorna:
        pd.DataFrame: DataFrame amb les columnes "Team" i "TotalPoints"
    """
    # Filtrem els partits jugats des de 1995
    data_from_1995 = data[data["Year"] >= 1995]

    # Preparem els punts aconseguits pels equips quan juguen com a locals
    points_home = (
        data_from_1995[["HomeTeam", "points_home"]]
        .rename(columns={"HomeTeam": "Team", "points_home": "Points"})
    )

    # Preparem els punts aconseguits pels equips quan juguen com a visitants
    points_away = (
        data_from_1995[["AwayTeam", "points_away"]]
        .rename(columns={"AwayTeam": "Team", "points_away": "Points"})
    )

    # Unim en un sol DataFrame els punts locals i visitants
    all_points = pd.concat([points_home, points_away])

    # Agrupem per equip i sumem els punts totals acumulats
    df_total_points = ( 
            all_points
            .groupby("Team")["Points"]
            .sum().sort_values(ascending=False)
            .reset_index(name="TotalPoints")
    )

    return df_total_points


def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """
    Retorna l'equip amb més punts.

    Arguments:
        df_total_points (pd.DataFrame): DataFrame amb els punts totals per cada equip. 

    Retorna:
        str: Nom de l'equip amb més punts.
    """
    # Localitzem la fila amb el valor màxim de punts 
    winner_row = df_total_points.loc[df_total_points["TotalPoints"].idxmax()]

    # Obtenim el nom de l'equip guanyador
    winner = winner_row["Team"]

    return winner

