"""Quiz 9"""

import re


def get_ppsn_message(ppsn: str) -> str:
    """Return a validation message for the given PPSN or SWIN string."""
    is_valid_pre_2012_ppsn = re.fullmatch(r"\d{7}[A-Za-z]", ppsn)
    is_valid_post_2013_ppsn = re.fullmatch(r"\d{7}[A-Za-z]{2}", ppsn)
    is_valid_swin = re.fullmatch(r"\d{6}[A-Za-z]?", ppsn)

    if is_valid_post_2013_ppsn:
        return "Valid PPSN 2013-present"
    if is_valid_pre_2012_ppsn:
        return "Valid PPSN up to 2012"
    if is_valid_swin:
        return "Valid SWIN pre-1979"
    return "Not a valid PPSN or SWIN"


def main() -> None:
    """Main function."""
    ppsn = input("Enter the PPSN/SWIN: ")
    print(get_ppsn_message(ppsn))


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()

import re


def main() -> None:
    """Find the PPS Number of the employee with the highest salary."""
    salaries: dict[str, int] = {}

    with open("employees.txt") as f:
        for line in f:
            match = re.search(r"(\d{7}[A-Za-z]{1,2})\s+(\d+)", line)
            if match:
                ppsn = match.group(1)
                salary = int(match.group(2))
                salaries[ppsn] = salary

    top_ppsn = max(salaries, key=salaries.get)
    print(f"PPSN of employee with the highest salary: {top_ppsn}")


if __name__ == "__main__":
    main()


import re


def main() -> None:
    """Find the department with the highest number of employees."""
    departments: dict[str, int] = {}

    with open("employees.txt") as f:
        contents = f.read()

    found = re.findall(r"\d{7}[A-Za-z]{1,2}\s+\d+\s+(\w+)", contents)

    for dept in found:
        if dept not in departments:
            departments[dept] = 1
        else:
            departments[dept] += 1

    top_dept = max(departments, key=departments.get)
    print(f"Department with most employees: {top_dept}")


if __name__ == "__main__":
    main()


import re


def main() -> None:
    """Count HTTP response status code frequencies in an access log file."""
    filename = input("Enter the filename: ")
    status_codes_dict: dict[str, int] = {}

    pattern = re.compile(r'HTTP/1\.[01]" (\d{3})')

    with open(filename) as f:
        for line in f:
            match = re.search(pattern, line)
            if match:
                code = match.group(1)
                if code not in status_codes_dict:
                    status_codes_dict[code] = 1
                else:
                    status_codes_dict[code] += 1

    print("Code Frequency")
    for code in sorted(status_codes_dict):
        print(f"{str(code):6} {status_codes_dict[code]:>6}")


if __name__ == "__main__":
    main()


import re


def main() -> None:
    """Display top scorer, team with most goals, and team with most players."""
    filename = input("Enter the filename: ")

    with open(filename) as f:
        contents = f.read()

    # Find all goal blocks: a number followed by one or more player (Team) lines
    blocks = re.findall(r"(\d+)\n((?:[A-Za-z ]+ \([A-Za-z ]+\)\n?)+)", contents)

    top_scorer = ""
    top_goals = 0
    team_goals: dict[str, int] = {}
    team_players: dict[str, int] = {}

    for goals_str, players_block in blocks:
        goals = int(goals_str)
        players = re.findall(r"([A-Za-z ]+) \(([A-Za-z ]+)\)", players_block)

        for player, team in players:
            player = player.strip()
            team = team.strip()

            if goals > top_goals:
                top_goals = goals
                top_scorer = player

            team_goals[team] = team_goals.get(team, 0) + goals

            if team not in team_players:
                team_players[team] = 1
            else:
                team_players[team] += 1

    best_goals_team = max(team_goals, key=team_goals.get)
    best_players_team = max(team_players, key=team_players.get)

    print(f"Top Scorer: {top_scorer}")
    print(f"Team with most goals: {best_goals_team}")
    print(f"Team with most players: {best_players_team}")


if __name__ == "__main__":
    main()
