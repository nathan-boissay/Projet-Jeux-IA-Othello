import json

EMPTY = 0
BLACK = 1
WHITE = -1

class OthelloBoard:
    def __init__(self):
        self.size = 8
        self.grid = [[EMPTY for _ in range(self.size)] for _ in range(self.size)]
        self._initialize_board()
        self.current_player = BLACK
        
    def _initialize_board(self):
        # Place the 4 starting pieces
        self.grid[3][3] = WHITE
        self.grid[4][4] = WHITE
        self.grid[3][4] = BLACK
        self.grid[4][3] = BLACK

    def is_on_board(self, r, c):
        return 0 <= r < self.size and 0 <= c < self.size

    def get_valid_moves(self, player):
        valid_moves = []
        for r in range(self.size):
            for c in range(self.size):
                if self.is_valid_move(r, c, player):
                    valid_moves.append((r, c))
        return valid_moves

    def is_valid_move(self, r, c, player):
        if self.grid[r][c] != EMPTY:
            return False

        opponent = -player
        valid = False

        # Check all 8 directions
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            pieces_to_flip = []
            
            while self.is_on_board(nr, nc) and self.grid[nr][nc] == opponent:
                pieces_to_flip.append((nr, nc))
                nr += dr
                nc += dc
                
            if pieces_to_flip and self.is_on_board(nr, nc) and self.grid[nr][nc] == player:
                valid = True
                break # Just checking validity, no need to find all flips

        return valid

    def apply_move(self, r, c, player):
        if not self.is_valid_move(r, c, player):
            return False

        self.grid[r][c] = player
        opponent = -player
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            pieces_to_flip = []
            
            while self.is_on_board(nr, nc) and self.grid[nr][nc] == opponent:
                pieces_to_flip.append((nr, nc))
                nr += dr
                nc += dc
                
            if pieces_to_flip and self.is_on_board(nr, nc) and self.grid[nr][nc] == player:
                for fr, fc in pieces_to_flip:
                    self.grid[fr][fc] = player

        # Change turns
        self.current_player = opponent
        # If the next player has no valid moves, turn goes back
        if not self.get_valid_moves(self.current_player):
            self.current_player = -self.current_player

        return True

    def get_score(self):
        black_count = sum(row.count(BLACK) for row in self.grid)
        white_count = sum(row.count(WHITE) for row in self.grid)
        return {BLACK: black_count, WHITE: white_count}

    def is_game_over(self):
        # Game is over if neither player has valid moves
        return len(self.get_valid_moves(BLACK)) == 0 and len(self.get_valid_moves(WHITE)) == 0

    def get_winner(self):
        score = self.get_score()
        if score[BLACK] > score[WHITE]:
            return BLACK
        elif score[WHITE] > score[BLACK]:
            return WHITE
        return EMPTY

    def clone(self):
        # Deep copy for AI simulations
        import copy
        new_board = OthelloBoard()
        new_board.grid = copy.deepcopy(self.grid)
        new_board.current_player = self.current_player
        return new_board

    # --- Methods for Part II (Save/Load) ---
    def save_state(self, filepath):
        state = {
            "grid": self.grid,
            "current_player": self.current_player
        }
        with open(filepath, 'w') as f:
            json.dump(state, f)

    def load_state(self, filepath):
        try:
            with open(filepath, 'r') as f:
                state = json.load(f)
                self.grid = state["grid"]
                self.current_player = state["current_player"]
            return True
        except Exception as e:
            print(f"Error loading game: {e}")
            return False
