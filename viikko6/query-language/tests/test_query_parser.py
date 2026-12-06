import unittest

from player import Player
from query_parser import parse
from statistics import Statistics


class StubReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class TestQueryParserConditions(unittest.TestCase):
    def test_team_condition_matches_the_requested_team(self):
        matcher = parse("team = NYR")

        self.assertTrue(matcher.test(Player("Alex", "NYR", 0, 0)))
        self.assertFalse(matcher.test(Player("Alex", "BOS", 0, 0)))

    def test_greater_than_or_equal_condition_includes_boundary(self):
        matcher = parse("goals >= 10")

        self.assertTrue(matcher.test(Player("Alex", "NYR", 10, 0)))
        self.assertFalse(matcher.test(Player("Alex", "NYR", 9, 0)))

    def test_less_than_condition_excludes_boundary(self):
        matcher = parse("goals < 10")

        self.assertTrue(matcher.test(Player("Alex", "NYR", 9, 0)))
        self.assertFalse(matcher.test(Player("Alex", "NYR", 10, 0)))

    def test_and_condition_requires_both_conditions(self):
        matcher = parse("team = NYR and goals >= 10")

        self.assertTrue(matcher.test(Player("Alex", "NYR", 10, 0)))
        self.assertFalse(matcher.test(Player("Alex", "NYR", 9, 0)))
        self.assertFalse(matcher.test(Player("Alex", "BOS", 10, 0)))

    def test_and_binds_more_strongly_than_or(self):
        matcher = parse("team = NYR or team = BOS and goals >= 10")

        self.assertTrue(matcher.test(Player("Alex", "NYR", 0, 0)))
        self.assertFalse(matcher.test(Player("Alex", "BOS", 9, 0)))
        self.assertTrue(matcher.test(Player("Alex", "BOS", 10, 0)))
        self.assertFalse(matcher.test(Player("Alex", "OTT", 10, 0)))

    def test_not_negates_a_team_condition(self):
        matcher = parse("not team = NYR")

        self.assertFalse(matcher.test(Player("Alex", "NYR", 0, 0)))
        self.assertTrue(matcher.test(Player("Alex", "BOS", 0, 0)))

    def test_not_negates_a_numeric_condition(self):
        matcher = parse("not goals < 10")

        self.assertFalse(matcher.test(Player("Alex", "NYR", 9, 0)))
        self.assertTrue(matcher.test(Player("Alex", "NYR", 10, 0)))

    def test_not_binds_more_strongly_than_and(self):
        matcher = parse("not team = NYR and goals >= 10")

        self.assertFalse(matcher.test(Player("Alex", "NYR", 10, 0)))
        self.assertTrue(matcher.test(Player("Alex", "BOS", 10, 0)))
        self.assertFalse(matcher.test(Player("Alex", "BOS", 9, 0)))

    def test_task_five_example_returns_expected_players(self):
        players = [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Artemi Panarin", "NYR", 49, 71),
            Player("Sidney Crosby", "PIT", 17, 30),
        ]
        stats = Statistics(StubReader(players))

        matching_players = stats.matches(
            parse("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox"],
            [player.name for player in matching_players],
        )

    def test_task_six_example_combines_both_or_branches(self):
        players = [
            Player("Nick Seeler", "PHI", 3, 17),
            Player("Jamie Drysdale", "PHI", 7, 13),
            Player("Egor Zamula", "PHI", 3, 12),
            Player("Leon Draisaitl", "EDM", 52, 54),
            Player("Rasmus Ristolainen", "PHI", 4, 15),
            Player("Evan Bouchard", "EDM", 14, 53),
            Player("Travis Sanheim", "PHI", 8, 22),
            Player("Connor McDavid", "EDM", 26, 74),
            Player("Cam York", "PHI", 4, 13),
            Player("Sidney Crosby", "PIT", 17, 30),
        ]
        stats = Statistics(StubReader(players))

        matching_players = stats.matches(
            parse(
                "team = PHI and assists >= 10 and goals < 10 "
                "or team = EDM and points >= 50"
            )
        )

        self.assertEqual(
            [
                "Nick Seeler",
                "Jamie Drysdale",
                "Egor Zamula",
                "Leon Draisaitl",
                "Rasmus Ristolainen",
                "Evan Bouchard",
                "Travis Sanheim",
                "Connor McDavid",
                "Cam York",
            ],
            [player.name for player in matching_players],
        )

    def test_invalid_queries_raise_value_error(self):
        invalid_queries = [
            "",
            "team =",
            "goals > 10",
            "goals = 10",
            "team >= 10",
            "team = NYR and",
            "team = NYR or",
            "not",
            "team = NYR and not",
            "(team = NYR)",
        ]

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
