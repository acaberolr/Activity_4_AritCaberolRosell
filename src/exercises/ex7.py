"""
Exercici 7 de la PAC4.

"""

import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
from src import config

def graf(data: pd.DataFrame, selected_teams: list[str]) -> None:
    """
    Genera un graf de connexions entre els equips seleccionats.

    Arguments:
        data (pd.DataFrame): Dataset amb les dades dels partits.
        selected_teams (list[str]): Llista amb els equips seleccionats.

    Retorna:
        None
    """

    # Filtrem només els partits on local i visitant estan dins dels equips seleccionats
    data_filtrat = data[ (data["HomeTeam"].isin(selected_teams)) 
                        & (data["AwayTeam"].isin(selected_teams))].copy()

    # Creem dues columnes auxiliars per ordenar alfabèticament cada parella d'equips
    data_filtrat["Team1"] = data_filtrat[["HomeTeam", "AwayTeam"]].min(axis=1)
    data_filtrat["Team2"] = data_filtrat[["HomeTeam", "AwayTeam"]].max(axis=1)

    # Comptem quants partits hi ha entre cada parella d'equips
    connections = ( data_filtrat.groupby(["Team1", "Team2"]).size().reset_index(name="Connections"))

    # Creem el graf
    G = nx.Graph()

    # Afegim els equips seleccionats com a nodes
    G.add_nodes_from(selected_teams)

    # Afegim les connexions entre equips amb el pes
    for _, row in connections.iterrows():
        G.add_edge(row["Team1"],row["Team2"],weight=row["Connections"])

    # Definim la posició dels nodes
    pos = nx.spring_layout(G, seed=42)

    # Creem la figura
    plt.figure(figsize=(10, 6))

    # Dibuixem els nodes del graf
    nx.draw_networkx_nodes( G, pos, node_size=2500)

    # Dibuixem les arestes entre equips
    nx.draw_networkx_edges( G, pos, width=2 )

    # Dibuixem les etiquetes dels equips
    nx.draw_networkx_labels( G, pos, font_size=10, font_weight="bold" )

    # Preparem les etiquetes de les arestes amb el número de connexions
    edge_labels = nx.get_edge_attributes(G, "weight")

    # Dibuixem el número de connexions
    nx.draw_networkx_edge_labels( G, pos, edge_labels=edge_labels, font_size=10 )

    # Afegim el títol
    plt.title("Graf de connexions entre els 5 equips amb més punts acumulats")

    # Eliminem els eixos
    plt.axis("off")

    # Ajustem marges
    plt.tight_layout()
    # Desem la gràfica en format PNG
    filename = (
            f"{config.IMG_DIR}/grafica_graf_connexions_5_equips_mes_punts_"
            f"{config.NOM_ALUMNE}_"
            f"{config.DATE_TIME}.png"
      )
    plt.savefig(filename)
    plt.show()

