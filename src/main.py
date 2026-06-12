from IPython.display import display
from src.exercises import ex1, ex2, ex3, ex4, ex5, ex6, ex7
from src import config


def main() -> None:
    """Funció principal que executa els exercicis de la PAC4."""
    
    #ex1
    data = ex1.load_and_eda(config.FILE)

    ex1.plot_home_away_goals(data)

    #ex2
    matches_team_total = ex2.total_matches(data)
    # Mostrem les 10 primeres files
    print(matches_team_total.head(10))

    ex2.plot_matches_team_total(matches_team_total)

    #ex3
    distr_goals_home, distr_goals_away = ex3.goals_distribution(data)

    print("Distribució de gols locals")
    print(distr_goals_home)

    print("\nDistribució de gols visitants")
    print(distr_goals_away)

    ex3.plot_goals_ditribution(distr_goals_home, distr_goals_away)

    #ex4
    ftr = ex4.FTR(data)
    # Mostrem el DataFrame
    print(display(ftr))

    # Calculem el percentatge de partits guanyats en local
    percent_home_wins = (ftr.loc["Home win", "NumMatches"] / ftr["NumMatches"].sum()) * 100
    print(f"Percentatge de partits guanyats pels locals: {percent_home_wins:.2f}%")

    ex4.plot_ftr(ftr)

    #ex5
    data = ex5.add_points(data)
    # Mostrem les 10 primeres files
    print(display(data.head(10)))

    df_total_points = ex5.fun_total_points(data)
    # Mostrem les 10 primeres files
    print(display(df_total_points.head(10)))

    winner = ex5.alltime_winner(df_total_points)
    print(f"El guanyador històric és: {winner}")

    #ex6
    home_goals, away_goals, total_goals = ex6.fun_total_goals(data) 
    print(home_goals, away_goals, total_goals)

    home_goals_by_team, away_goals_by_team, total_goals_by_team = ex6.fun_total_goals_by_team(data)
    # Mostrem les 10 primeres files
    print(display(total_goals_by_team.head(10)))

    summary_1996_2025 = ex6.fun_summary_1996_2025(df_total_points, home_goals_by_team, away_goals_by_team, total_goals_by_team)
    # Mostrem les 10 primeres files
    print(display(summary_1996_2025.head(10)))

    ex6.podium(summary_1996_2025)

    #ex7

    selected_teams = summary_1996_2025.head(5)["Team"].tolist()
    ex7.graf(data, selected_teams)


if __name__ == "__main__":
    main()
