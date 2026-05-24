class AIEngine:
    def __init__(self, difficulty=1):
        self.difficulty = difficulty
        self.evaluator = None

    def get_best_move(self, game_state):
        return None

    def set_difficulty(self, level):
        self.difficulty = level
