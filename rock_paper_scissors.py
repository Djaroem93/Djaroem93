"""
Permainan Batu Kertas Gunting
Permainan sederhana di mana pemain berkompetisi melawan komputer.
Permainan melacak skor dan berlanjut hingga pemain keluar.
Tersedia dalam mode CLI dan GUI.
"""

import random
import tkinter as tk
from tkinter import messagebox


def compute_winner(player_move, computer_move):
    """
    Menentukan pemenang ronde.
    
    Args:
        player_move: Pilihan pemain (batu, kertas, atau gunting)
        computer_move: Pilihan komputer (batu, kertas, atau gunting)
    
    Returns:
        str: "player" jika pemain menang, "computer" jika komputer menang, "tie" jika seri
    """
    if player_move == computer_move:
        return "tie"
    
    win_conditions = {
        "batu": "gunting",
        "kertas": "batu",
        "gunting": "kertas"
    }
    
    if win_conditions.get(player_move) == computer_move:
        return "player"
    return "computer"


def get_computer_move():
    """
    Menghasilkan pilihan acak untuk komputer.
    
    Returns:
        str: Pilihan acak "batu", "kertas", atau "gunting"
    """
    return random.choice(["batu", "kertas", "gunting"])


def get_player_move():
    """
    Mendapatkan pilihan pemain dengan validasi input.
    
    Returns:
        str: Pilihan pemain (batu, kertas, gunting, atau keluar)
    """
    valid_moves = ["batu", "kertas", "gunting", "keluar"]
    shorthand = {"b": "batu", "k": "kertas", "g": "gunting"}
    
    while True:
        move = input("Masukkan pilihan Anda (batu/kertas/gunting atau b/k/g) atau 'keluar' untuk berhenti: ").lower().strip()
        
        # Konversi shorthand ke nama lengkap
        if move in shorthand:
            move = shorthand[move]
        
        if move in valid_moves:
            return move
        
        print("Pilihan tidak valid! Silakan masukkan batu, kertas, gunting, atau keluar.")


def display_round_result(player_move, computer_move, result):
    """
    Menampilkan hasil dari satu ronde.
    
    Args:
        player_move: Pilihan pemain
        computer_move: Pilihan komputer
        result: Hasil ronde (player, computer, atau tie)
    """
    print(f"\nAnda memilih: {player_move.capitalize()}")
    print(f"Komputer memilih: {computer_move.capitalize()}")
    
    if result == "tie":
        print("Seri!")
    elif result == "player":
        print("Anda menang ronde ini! 🎉")
    else:
        print("Komputer menang ronde ini! 🤖")


def display_score(player_score, computer_score, ties=0):
    """
    Menampilkan skor saat ini.
    
    Args:
        player_score: Skor pemain saat ini
        computer_score: Skor komputer saat ini
        ties: Jumlah permainan seri (default: 0)
    """
    total_rounds = player_score + computer_score + ties
    print(f"\n{'=' * 45}")
    print(f"{'PAPAN SKOR':^45}")
    print(f"{'=' * 45}")
    print(f"Kemenangan Pemain:   {player_score:>3}")
    print(f"Kemenangan Komputer: {computer_score:>3}")
    print(f"Seri:                {ties:>3}")
    print(f"{'-' * 45}")
    print(f"Total Ronde:         {total_rounds:>3}")
    print(f"{'=' * 45}\n")


def cli_loop():
    """
    Loop permainan utama yang menangani interaksi CLI dan alur permainan.
    """
    print("\n" + "=" * 50)
    print("SELAMAT DATANG DI PERMAINAN BATU KERTAS GUNTING!")
    print("=" * 50 + "\n")
    
    player_score = 0
    computer_score = 0
    ties = 0
    
    while True:
        player_move = get_player_move()
        
        if player_move == "keluar":
            print("\n" + "=" * 50)
            print("Terima kasih sudah bermain!")
            print("=" * 50)
            print("\nStatistik Akhir:")
            display_score(player_score, computer_score, ties)
            break
        
        computer_move = get_computer_move()
        result = compute_winner(player_move, computer_move)
        
        # Update skor
        if result == "player":
            player_score += 1
        elif result == "computer":
            computer_score += 1
        else:
            ties += 1
        
        display_round_result(player_move, computer_move, result)
        display_score(player_score, computer_score, ties)


class RockPaperScissorsGUI:
    """
    Versi GUI dari Batu Kertas Gunting menggunakan Tkinter.
    """
    
    def __init__(self, root):
        """Inisialisasi GUI."""
        self.root = root
        self.root.title("Batu Kertas Gunting")
        self.root.geometry("520x670")
        self.root.resizable(False, False)
        
        # Pelacakan skor
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        
        # Setup UI
        self.setup_ui()
        
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.quit_game)
    
    def setup_ui(self):
        """Membuat semua elemen UI."""
        # Judul
        title_label = tk.Label(
            self.root,
            text="🎮 Batu Kertas Gunting 🎮",
            font=("Arial", 22, "bold"),
            pady=15
        )
        title_label.pack()
        
        # Frame papan skor
        self.score_frame = tk.Frame(self.root, bg="#34495e", pady=15, relief=tk.RAISED, bd=2)
        self.score_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Judul papan skor
        scoreboard_title = tk.Label(
            self.score_frame,
            text="📊 PAPAN SKOR",
            font=("Arial", 13, "bold"),
            bg="#34495e",
            fg="white"
        )
        scoreboard_title.pack(pady=(0, 5))
        
        # Kontainer skor
        score_container = tk.Frame(self.score_frame, bg="#34495e")
        score_container.pack(pady=8)
        
        # Skor pemain
        player_frame = tk.Frame(score_container, bg="#2ecc71", padx=18, pady=12, relief=tk.RAISED, bd=2)
        player_frame.grid(row=0, column=0, padx=8)
        
        tk.Label(
            player_frame,
            text="Pemain",
            font=("Arial", 11, "bold"),
            bg="#2ecc71",
            fg="white"
        ).pack()
        
        self.player_score_label = tk.Label(
            player_frame,
            text="0",
            font=("Arial", 24, "bold"),
            bg="#2ecc71",
            fg="white"
        )
        self.player_score_label.pack()
        
        # Seri
        ties_frame = tk.Frame(score_container, bg="#3498db", padx=18, pady=12, relief=tk.RAISED, bd=2)
        ties_frame.grid(row=0, column=1, padx=8)
        
        tk.Label(
            ties_frame,
            text="Seri",
            font=("Arial", 11, "bold"),
            bg="#3498db",
            fg="white"
        ).pack()
        
        self.ties_label = tk.Label(
            ties_frame,
            text="0",
            font=("Arial", 24, "bold"),
            bg="#3498db",
            fg="white"
        )
        self.ties_label.pack()
        
        # Skor komputer
        computer_frame = tk.Frame(score_container, bg="#e74c3c", padx=18, pady=12, relief=tk.RAISED, bd=2)
        computer_frame.grid(row=0, column=2, padx=8)
        
        tk.Label(
            computer_frame,
            text="Komputer",
            font=("Arial", 11, "bold"),
            bg="#e74c3c",
            fg="white"
        ).pack()
        
        self.computer_score_label = tk.Label(
            computer_frame,
            text="0",
            font=("Arial", 24, "bold"),
            bg="#e74c3c",
            fg="white"
        )
        self.computer_score_label.pack()
        
        # Total ronde
        self.total_rounds_label = tk.Label(
            self.score_frame,
            text="Total Ronde: 0",
            font=("Arial", 11, "bold"),
            bg="#34495e",
            fg="#ecf0f1"
        )
        self.total_rounds_label.pack(pady=(8, 0))
        
        # Label instruksi
        instruction_label = tk.Label(
            self.root,
            text="✨ Pilih langkah Anda ✨",
            font=("Arial", 13, "bold"),
            pady=12
        )
        instruction_label.pack()
        
        # Frame tombol pilihan
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)
        
        # Tombol Batu
        self.rock_button = tk.Button(
            button_frame,
            text="🪨\nBatu",
            font=("Arial", 15, "bold"),
            width=10,
            height=4,
            command=lambda: self.play_round("batu"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            cursor="hand2",
            relief=tk.RAISED,
            bd=3
        )
        self.rock_button.grid(row=0, column=0, padx=8)
        
        # Tombol Kertas
        self.paper_button = tk.Button(
            button_frame,
            text="📄\nKertas",
            font=("Arial", 15, "bold"),
            width=10,
            height=4,
            command=lambda: self.play_round("kertas"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            cursor="hand2",
            relief=tk.RAISED,
            bd=3
        )
        self.paper_button.grid(row=0, column=1, padx=8)
        
        # Tombol Gunting
        self.scissors_button = tk.Button(
            button_frame,
            text="✂️\nGunting",
            font=("Arial", 15, "bold"),
            width=10,
            height=4,
            command=lambda: self.play_round("gunting"),
            bg="#2ecc71",
            fg="white",
            activebackground="#27ae60",
            activeforeground="white",
            cursor="hand2",
            relief=tk.RAISED,
            bd=3
        )
        self.scissors_button.grid(row=0, column=2, padx=8)
        
        # Area tampilan hasil
        self.result_frame = tk.Frame(self.root, bg="#ecf0f1", relief=tk.SUNKEN, bd=2)
        self.result_frame.pack(fill=tk.BOTH, padx=20, pady=15, expand=True)
        
        self.result_label = tk.Label(
            self.result_frame,
            text="Pilih langkah Anda untuk memulai permainan!",
            font=("Arial", 13),
            bg="#ecf0f1",
            wraplength=450,
            justify=tk.CENTER,
            pady=20
        )
        self.result_label.pack(expand=True)
        
        # Frame tombol kontrol
        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=12)
        
        # Tombol Reset
        reset_button = tk.Button(
            control_frame,
            text="🔄 Reset Skor",
            font=("Arial", 11, "bold"),
            command=self.reset_score,
            bg="#95a5a6",
            fg="white",
            activebackground="#7f8c8d",
            activeforeground="white",
            width=14,
            cursor="hand2",
            relief=tk.RAISED,
            bd=2
        )
        reset_button.pack(side=tk.LEFT, padx=8)
        
        # Tombol Keluar
        quit_button = tk.Button(
            control_frame,
            text="❌ Keluar",
            font=("Arial", 11, "bold"),
            command=self.quit_game,
            bg="#34495e",
            fg="white",
            activebackground="#2c3e50",
            activeforeground="white",
            width=14,
            cursor="hand2",
            relief=tk.RAISED,
            bd=2
        )
        quit_button.pack(side=tk.LEFT, padx=8)
    
    def play_round(self, player_move):
        """
        Memainkan satu ronde permainan.
        
        Args:
            player_move: Pilihan pemain (batu, kertas, atau gunting)
        """
        computer_move = get_computer_move()
        result = compute_winner(player_move, computer_move)
        
        # Update skor
        if result == "player":
            self.player_score += 1
        elif result == "computer":
            self.computer_score += 1
        else:
            self.ties += 1
        
        # Update UI
        self.update_score_display()
        self.display_result(player_move, computer_move, result)
    
    def update_score_display(self):
        """Memperbarui tampilan skor."""
        self.player_score_label.config(text=str(self.player_score))
        self.computer_score_label.config(text=str(self.computer_score))
        self.ties_label.config(text=str(self.ties))
        
        total_rounds = self.player_score + self.computer_score + self.ties
        self.total_rounds_label.config(text=f"Total Ronde: {total_rounds}")
    
    def display_result(self, player_move, computer_move, result):
        """
        Menampilkan hasil ronde.
        
        Args:
            player_move: Pilihan pemain
            computer_move: Pilihan komputer
            result: Hasil ronde
        """
        move_emoji = {
            "batu": "🪨",
            "kertas": "📄",
            "gunting": "✂️"
        }
        
        result_text = f"Anda memilih: {move_emoji[player_move]} {player_move.upper()}\n"
        result_text += f"Komputer memilih: {move_emoji[computer_move]} {computer_move.upper()}\n\n"
        
        if result == "tie":
            result_text += "🤝 SERI! 🤝"
            self.result_label.config(fg="#3498db", font=("Arial", 13, "bold"))
        elif result == "player":
            result_text += "🎉 ANDA MENANG! 🎉"
            self.result_label.config(fg="#27ae60", font=("Arial", 13, "bold"))
        else:
            result_text += "🤖 KOMPUTER MENANG! 🤖"
            self.result_label.config(fg="#e74c3c", font=("Arial", 13, "bold"))
        
        self.result_label.config(text=result_text)
    
    def reset_score(self):
        """Reset skor ke 0-0-0."""
        if messagebox.askyesno("Reset Skor", "Apakah Anda yakin ingin mereset skor?"):
            self.player_score = 0
            self.computer_score = 0
            self.ties = 0
            self.update_score_display()
            self.result_label.config(
                text="Skor telah direset! Pilih langkah Anda untuk memulai!",
                fg="black",
                font=("Arial", 13)
            )
    
    def quit_game(self):
        """Keluar dari permainan."""
        if messagebox.askyesno("Keluar", "Apakah Anda yakin ingin keluar dari permainan?"):
            self.root.destroy()


def start_gui():
    """Meluncurkan versi GUI dari permainan."""
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("🎮 PERMAINAN BATU KERTAS GUNTING 🎮")
    print("=" * 50)
    print("\n1. Bermain di Terminal (CLI)")
    print("2. Bermain dengan GUI")
    print("\n" + "=" * 50)
    
    while True:
        choice = input("\nPilih mode (1 atau 2): ").strip()
        
        if choice == "1":
            cli_loop()
            break
        elif choice == "2":
            start_gui()
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1 atau 2.")
