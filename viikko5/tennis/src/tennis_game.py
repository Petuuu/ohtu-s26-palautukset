SCORES = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty"}


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._get_score_when_even()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            return self._get_score_when_winning(self.player1_score - self.player2_score)
        return self._get_score_when_unequal()

    def _get_score_when_even(self):
        if self.player1_score < 3:
            return SCORES[self.player1_score] + "-All"
        return "Deuce"

    def _get_score_when_winning(self, diff):
        if diff == 1:
            return f"Advantage {self.player1_name}"
        elif diff == -1:
            return f"Advantage {self.player2_name}"
        elif diff >= 2:
            return f"Win for {self.player1_name}"
        return f"Win for {self.player2_name}"

    def _get_score_when_unequal(self):
        return "-".join([SCORES[self.player1_score], SCORES[self.player2_score]])
