from statistics import Statistics
from player_reader import PlayerReader
from query_builder import QueryBuilder
from query_parser import parse


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    query = QueryBuilder()
    matcher = parse("not team = NYR and goals >= 10")

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()
