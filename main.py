import pandas as pd
from nfl_predictions import analyze_game


def load_team_ratings():
    return pd.read_csv("team_ratings.csv")


def run_prediction(home_team, away_team, home_spread):
    ratings = load_team_ratings()

    home = ratings.loc[
        ratings["team"] == home_team
    ].iloc[0]

    away = ratings.loc[
        ratings["team"] == away_team
    ].iloc[0]

    return analyze_game(
        home_team,
        away_team,
        home["overall_rating"],
        away["overall_rating"],
        home_spread
    )


if __name__ == "__main__":
    print("NFL Model v1.0")
    print("Team ratings loaded when data is added.")
