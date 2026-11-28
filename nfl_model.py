"""
NFL Model v1.0
NFL game projections and ATS evaluation.
"""

MODEL_NAME = "NFL Model"
MODEL_VERSION = "1.0"

# Historical data split
TRAIN_YEARS = (1999, 2018)
VALIDATION_YEARS = (2019, 2021)
TEST_YEARS = (2022, 2025)

# Minimum projected ATS edge for a qualifying pick
ATS_EDGE_THRESHOLD = 4.0


def project_game(home_rating, away_rating, home_field_advantage=1.5):
    """Return projected home-team scoring margin."""
    return home_rating - away_rating + home_field_advantage


def calculate_ats_edge(projected_home_margin, sportsbook_home_spread):
    """Positive edge favors the home team against the spread."""
    return projected_home_margin + sportsbook_home_spread


def qualify_pick(ats_edge):
    """Check whether a pick meets the minimum edge threshold."""
    return abs(ats_edge) >= ATS_EDGE_THRESHOLD
