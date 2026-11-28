# NFL Model v1.0 - Prediction Engine

from config import ATS_EDGE_THRESHOLD


def predict_game(home_rating, away_rating, home_field_advantage=1.5):
    projected_margin = (
        home_rating - away_rating + home_field_advantage
    )
    return round(projected_margin, 2)


def calculate_edge(projected_home_margin, home_spread):
    return round(projected_home_margin + home_spread, 2)


def get_pick(edge):
    if edge >= ATS_EDGE_THRESHOLD:
        return "HOME"
    elif edge <= -ATS_EDGE_THRESHOLD:
        return "AWAY"
    return "NO BET"


def analyze_game(home_team, away_team,
                 home_rating, away_rating, home_spread):

    margin = predict_game(home_rating, away_rating)
    edge = calculate_edge(margin, home_spread)

    return {
        "home_team": home_team,
        "away_team": away_team,
        "projected_home_margin": margin,
        "ats_edge": edge,
        "pick": get_pick(edge)
    }
