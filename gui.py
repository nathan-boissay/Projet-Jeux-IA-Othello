import tkinter as tk
from tkinter import messagebox, filedialog
from model import OthelloBoard, BLACK, WHITE, EMPTY
from ai import get_best_move
import json
import threading
import time

class OthelloGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Othello - Projet IA 2025")
        self.root.resizable(False, False)

        self.cell_size = 70
        self.board_size = 8
        self.canvas_size = self.cell_size * self.board_size

        # Game state
        self.board = OthelloBoard()
        # Modes: "PvP" (Player vs Player), "PvE" (Player vs AI)
        self.game_mode = tk.StringVar(value="PvE")
        self.ai_level = tk.IntVar(value=4) # Depth of AlphaBeta
        self.ai_player = WHITE # By default AI is White
        self.is_ai_thinking = False
        self.last_move = None

        self._setup_ui()
        self._update_ui()

    def _setup_ui(self):
        # Top Frame for Info
        self.info_frame = tk.Frame(self.root, bg="#2C3E50", pady=10)
        self.info_frame.pack(fill=tk.X)

        self.score_label = tk.Label(self.info_frame, text="Noir: 2  |  Blanc: 2", font=("Helvetica", 16, "bold"), fg="white", bg="#2C3E50")
        self.score_label.pack()

        self.turn_label = tk.Label(self.info_frame, text="Au tour de: NOIR", font=("Helvetica", 14), fg="#F1C40F", bg="#2C3E50")
        self.turn_label.pack()

        # Canvas for the board
        self.canvas = tk.Canvas(self.root, width=self.canvas_size, height=self.canvas_size, bg="#27AE60", highlightthickness=0)
        self.canvas.pack(padx=20, pady=20)
        self.canvas.bind("<Button-1>", self._handle_click)

        # Bottom Frame for controls
        self.control_frame = tk.Frame(self.root, pady=10)
        self.control_frame.pack(fill=tk.X)

        tk.Button(self.control_frame, text="Nouvelle Partie", command=self.new_game).pack(side=tk.LEFT, padx=10)
        tk.Button(self.control_frame, text="Sauvegarder", command=self.save_game).pack(side=tk.LEFT, padx=10)
        tk.Button(self.control_frame, text="Charger", command=self.load_game).pack(side=tk.LEFT, padx=10)
        
        # Menu for Settings
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Paramètres", menu=settings_menu)
        
        mode_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Mode de jeu", menu=mode_menu)
        mode_menu.add_radiobutton(label="Joueur vs Joueur", variable=self.game_mode, value="PvP", command=self._on_mode_change)
        mode_menu.add_radiobutton(label="Joueur vs Ordinateur", variable=self.game_mode, value="PvE", command=self._on_mode_change)
        
        level_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Niveau IA", menu=level_menu)
        level_menu.add_radiobutton(label="Facile (MinMax prof 2)", variable=self.ai_level, value=2)
        level_menu.add_radiobutton(label="Moyen (AlphaBeta prof 4)", variable=self.ai_level, value=4)
        level_menu.add_radiobutton(label="Difficile (AlphaBeta prof 6)", variable=self.ai_level, value=6)
        
        settings_menu.add_separator()
        settings_menu.add_command(label="Inverser les couleurs (Jouer Blanc)", command=self.swap_colors)

    def _draw_board(self):
        self.canvas.delete("all")
        
        # Draw grid
        for i in range(self.board_size):
            for j in range(self.board_size):
                x0, y0 = j * self.cell_size, i * self.cell_size
                x1, y1 = x0 + self.cell_size, y0 + self.cell_size
                self.canvas.create_rectangle(x0, y0, x1, y1, outline="#1E8449", width=2)
                
                # Draw pieces
                piece = self.board.grid[i][j]
                padding = 5
                if piece == BLACK:
                    self.canvas.create_oval(x0+padding, y0+padding, x1-padding, y1-padding, fill="black", outline="black")
                elif piece == WHITE:
                    self.canvas.create_oval(x0+padding, y0+padding, x1-padding, y1-padding, fill="white", outline="white")
                    
                # Highlight last move
                if self.last_move == (i, j):
                    # Draw a red dot in the center to indicate it's the last played piece
                    cx, cy = x0 + self.cell_size/2, y0 + self.cell_size/2
                    self.canvas.create_oval(cx-4, cy-4, cx+4, cy+4, fill="red", outline="red")

        # Part II: Draw valid moves indicators
        if not self.is_ai_thinking and not self.board.is_game_over():
            # Only show hints if it's a human's turn
            if self.game_mode.get() == "PvP" or (self.game_mode.get() == "PvE" and self.board.current_player != self.ai_player):
                valid_moves = self.board.get_valid_moves(self.board.current_player)
                for r, c in valid_moves:
                    x0, y0 = c * self.cell_size, r * self.cell_size
                    cx, cy = x0 + self.cell_size/2, y0 + self.cell_size/2
                    # Draw a small translucent circle (simulated with a colored circle)
                    color = "#2ECC71" if self.board.current_player == BLACK else "#ABEBC6"
                    self.canvas.create_oval(cx-10, cy-10, cx+10, cy+10, fill=color, outline="")

    def _update_ui(self):
        self._draw_board()
        scores = self.board.get_score()
        self.score_label.config(text=f"Noir: {scores[BLACK]}  |  Blanc: {scores[WHITE]}")
        
        if self.board.is_game_over():
            winner = self.board.get_winner()
            if winner == BLACK:
                self.turn_label.config(text="FIN DE PARTIE - NOIR GAGNE !", fg="#2ECC71")
            elif winner == WHITE:
                self.turn_label.config(text="FIN DE PARTIE - BLANC GAGNE !", fg="#2ECC71")
            else:
                self.turn_label.config(text="FIN DE PARTIE - ÉGALITÉ !", fg="#F1C40F")
        else:
            player_str = "NOIR" if self.board.current_player == BLACK else "BLANC"
            color = "#3498DB" if self.board.current_player == BLACK else "#ECF0F1"
            if self.is_ai_thinking:
                self.turn_label.config(text=f"L'Ordinateur ({player_str}) réfléchit...", fg="#E74C3C")
            else:
                self.turn_label.config(text=f"Au tour de: {player_str}", fg=color)

    def _handle_click(self, event):
        if self.is_ai_thinking or self.board.is_game_over():
            return
            
        if self.game_mode.get() == "PvE" and self.board.current_player == self.ai_player:
            return # Ignore clicks during AI turn (failsafe)

        c = event.x // self.cell_size
        r = event.y // self.cell_size
        
        if 0 <= r < self.board_size and 0 <= c < self.board_size:
            if self.board.is_valid_move(r, c, self.board.current_player):
                self._play_move(r, c)

    def _play_move(self, r, c):
        self.last_move = (r, c)
        self.board.apply_move(r, c, self.board.current_player)
        self._update_ui()
        self.root.update()

        if self.board.is_game_over():
            self._update_ui()
            return

        # Check if the next player has no moves (should be handled by model, but we need to notify)
        current = self.board.current_player
        valid_moves = self.board.get_valid_moves(current)
        if not valid_moves:
            player_str = "Noir" if current == BLACK else "Blanc"
            messagebox.showinfo("Passage de tour", f"{player_str} ne peut pas jouer et doit passer son tour.")
            self.board.current_player = -current # Pass turn manually if model didn't catch an edge case (model actually does it, this is just for UI msg)
            self._update_ui()
            self.root.update()

        # If PvE and it's AI's turn
        if self.game_mode.get() == "PvE" and self.board.current_player == self.ai_player and not self.board.is_game_over():
            self._trigger_ai_turn()

    def _trigger_ai_turn(self):
        self.is_ai_thinking = True
        self._update_ui()
        
        # Run AI in a separate thread to keep UI responsive
        threading.Thread(target=self._compute_ai_move).start()

    def _compute_ai_move(self):
        depth = self.ai_level.get()
        use_alpha_beta = depth >= 4 # Easy level uses plain MinMax, higher uses AlphaBeta
        
        move = get_best_move(self.board, depth, self.ai_player, use_alphabeta=use_alpha_beta)
        
        # Add a small delay so it doesn't feel instant on easy levels
        time.sleep(0.5)
        
        # After computation, update UI back on the main thread
        self.root.after(0, self._apply_ai_move, move)

    def _apply_ai_move(self, move):
        self.is_ai_thinking = False
        if move:
            r, c = move
            self._play_move(r, c)
        else:
             self._update_ui()

    def _on_mode_change(self):
        self.new_game()

    def swap_colors(self):
        if self.game_mode.get() != "PvE":
            messagebox.showinfo("Info", "L'inversion des rôles n'est utile qu'en mode Joueur vs Ordinateur.")
            return
            
        self.ai_player = -self.ai_player
        self.new_game()

    def new_game(self):
        if self.is_ai_thinking: return
        self.board = OthelloBoard()
        self.last_move = None
        self._update_ui()
        
        if self.game_mode.get() == "PvE" and self.board.current_player == self.ai_player:
            self._trigger_ai_turn()

    def save_game(self):
        if self.is_ai_thinking: return
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if file_path:
            self.board.save_state(file_path)
            messagebox.showinfo("Sauvegarde", "Partie sauvegardée avec succès !")

    def load_game(self):
        if self.is_ai_thinking: return
        file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if file_path:
            if self.board.load_state(file_path):
                self._update_ui()
                messagebox.showinfo("Chargement", "Partie chargée avec succès !")
                if self.game_mode.get() == "PvE" and self.board.current_player == self.ai_player:
                    self._trigger_ai_turn()
            else:
                messagebox.showerror("Erreur", "Impossible de charger la partie.")
