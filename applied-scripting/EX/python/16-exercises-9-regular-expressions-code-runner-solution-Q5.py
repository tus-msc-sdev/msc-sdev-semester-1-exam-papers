"""
Answer 5
Reads a top scorers file and shows the top scorer, the team with the most
goals and the team with the most players.
"""

import re
from dataclasses import dataclass, field

GOALS_PATTERN = r"\d+"
PLAYER_PATTERN = r"^([^(]+) \(([^)]+)\)"


@dataclass
class Stats:
    """Running totals for the top scorer,
    and for goals and players per team."""

    top_player: str = ""
    top_player_goals: int = 0
    team_goals: dict[str, int] = field(default_factory=dict)
    team_players: dict[str, int] = field(default_factory=dict)

    def process_team_player(self, player: str, team: str, goals: int) -> None:
        """Update team totals and top scorer."""
        self.team_goals[team] = self.team_goals.get(team, 0) + goals
        self.team_players[team] = self.team_players.get(team, 0) + 1

        if goals > self.top_player_goals:
            self.top_player_goals = goals
            self.top_player = player


def get_file_contents(filename: str) -> str:
    """Read and return the full contents of the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.read()


def calc_stats(contents: str) -> tuple[str, str, str]:
    """Return top scorer, team with most goals, and team with most players."""
    stats = Stats()
    goals_pattern = re.compile(GOALS_PATTERN)
    player_pattern = re.compile(PLAYER_PATTERN)
    goals = 0

    for line in contents.splitlines():
        line = line.strip()
        if re.fullmatch(goals_pattern, line):
            goals = int(line)
            continue
        match = re.search(player_pattern, line)
        if match:
            stats.process_team_player(match.group(1), match.group(2), goals)

    best_goals_team = max(stats.team_goals, key=stats.team_goals.get)
    best_players_team = max(stats.team_players, key=stats.team_players.get)

    return stats.top_player, best_goals_team, best_players_team


def main() -> None:
    """Main function."""
    filename = input("Enter the filename: ")
    contents = get_file_contents(filename)
    top_player, best_goals_team, best_players_team = calc_stats(contents)

    print(f"Top Scorer: {top_player}")
    print(f"Team with most goals: {best_goals_team}")
    print(f"Team with most players: {best_players_team}")


if __name__ == "__main__":
    main()
