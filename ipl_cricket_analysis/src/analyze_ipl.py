from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parents[1]
MATCH_FILE = BASE_DIR / "data" / "match_summary.csv"
BATTING_FILE = BASE_DIR / "data" / "batting_summary.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    matches = pd.read_csv(MATCH_FILE, parse_dates=["date"])
    batting = pd.read_csv(BATTING_FILE)
    return matches, batting


def print_summary(matches: pd.DataFrame, batting: pd.DataFrame) -> None:
    toss_impact = (matches["toss_winner"] == matches["winner"]).mean() * 100
    print("IPL / CRICKET DATA ANALYSIS")
    print("-" * 40)
    print(f"Matches Analyzed        : {len(matches)}")
    print(f"Teams Covered           : {matches[['team1', 'team2']].stack().nunique()}")
    print(f"Toss Winner Also Won    : {toss_impact:.2f}%")
    print()
    print("Top 5 Run Scorers")
    print(batting.sort_values("runs", ascending=False)[["player", "team", "runs"]].head(5).to_string(index=False))


def plot_team_wins(matches: pd.DataFrame) -> None:
    wins = matches["winner"].value_counts().reset_index()
    wins.columns = ["team", "wins"]
    plt.figure(figsize=(8, 5))
    sns.barplot(data=wins, x="team", y="wins", hue="team", palette="viridis", legend=False)
    plt.title("Wins by Team")
    plt.xlabel("Team")
    plt.ylabel("Wins")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "team_wins.png", dpi=200)
    plt.close()


def plot_top_batters(batting: pd.DataFrame) -> None:
    top_batters = batting.sort_values("runs", ascending=False).head(7)
    plt.figure(figsize=(9, 5))
    sns.barplot(data=top_batters, x="player", y="runs", hue="team", palette="Set2")
    plt.title("Top Run Scorers")
    plt.xlabel("Player")
    plt.ylabel("Runs")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_batters.png", dpi=200)
    plt.close()


def plot_venue_matches(matches: pd.DataFrame) -> None:
    venue_counts = matches["venue"].value_counts().reset_index()
    venue_counts.columns = ["venue", "matches"]
    plt.figure(figsize=(9, 5))
    sns.barplot(data=venue_counts, x="venue", y="matches", hue="venue", palette="magma", legend=False)
    plt.title("Matches by Venue")
    plt.xlabel("Venue")
    plt.ylabel("Matches")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "venue_matches.png", dpi=200)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    matches, batting = load_data()
    print_summary(matches, batting)
    plot_team_wins(matches)
    plot_top_batters(batting)
    plot_venue_matches(matches)
    print()
    print(f"Charts saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
