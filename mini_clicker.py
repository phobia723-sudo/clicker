import tkinter as tk
from tkinter import messagebox
import json
from pathlib import Path

SAVE_FILE = Path.home() / ".mini_clicker_save.json"

class Clicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Мини-кликер")
        self.root.geometry("420x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#171923")

        self.score = 0
        self.per_click = 1
        self.upgrade_cost = 25
        self.auto_level = 0
        self.auto_cost = 100

        self.load_game()

        tk.Label(root, text="МИНИ-КЛИКЕР", font=("Arial", 23, "bold"),
                 fg="#f7fafc", bg="#171923").pack(pady=(24, 6))
        tk.Label(root, text="Кликай, копи монеты и покупай улучшения!",
                 font=("Arial", 10), fg="#a0aec0", bg="#171923").pack(pady=(0, 20))

        self.score_label = tk.Label(root, text="", font=("Arial", 28, "bold"),
                                    fg="#68d391", bg="#171923")
        self.score_label.pack(pady=8)

        self.click_button = tk.Button(
            root, text="КЛИК!", command=self.click, font=("Arial", 20, "bold"),
            bg="#3182ce", fg="white", activebackground="#2b6cb0",
            activeforeground="white", relief="flat", width=14, height=2,
            cursor="hand2"
        )
        self.click_button.pack(pady=18)

        self.click_upgrade = tk.Button(
            root, text="", command=self.buy_click_upgrade,
            font=("Arial", 11), bg="#2d3748", fg="white",
            activebackground="#4a5568", activeforeground="white",
            relief="flat", width=31, height=2, cursor="hand2"
        )
        self.click_upgrade.pack(pady=7)

        self.auto_upgrade = tk.Button(
            root, text="", command=self.buy_auto_upgrade,
            font=("Arial", 11), bg="#2d3748", fg="white",
            activebackground="#4a5568", activeforeground="white",
            relief="flat", width=31, height=2, cursor="hand2"
        )
        self.auto_upgrade.pack(pady=7)

        self.info_label = tk.Label(root, text="", font=("Arial", 10),
                                   fg="#a0aec0", bg="#171923")
        self.info_label.pack(pady=15)

        tk.Button(root, text="Сбросить прогресс", command=self.reset,
                  font=("Arial", 9), bg="#742a2a", fg="white",
                  activebackground="#9b2c2c", relief="flat",
                  cursor="hand2").pack(pady=5)

        self.refresh()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.auto_tick()

    def load_game(self):
        try:
            data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
            self.score = max(0, int(data.get("score", 0)))
            self.per_click = max(1, int(data.get("per_click", 1)))
            self.upgrade_cost = max(25, int(data.get("upgrade_cost", 25)))
            self.auto_level = max(0, int(data.get("auto_level", 0)))
            self.auto_cost = max(100, int(data.get("auto_cost", 100)))
        except (OSError, ValueError, TypeError):
            pass

    def save_game(self):
        data = {
            "score": self.score, "per_click": self.per_click,
            "upgrade_cost": self.upgrade_cost,
            "auto_level": self.auto_level, "auto_cost": self.auto_cost
        }
        try:
            SAVE_FILE.write_text(json.dumps(data), encoding="utf-8")
        except OSError:
            pass

    def click(self):
        self.score += self.per_click
        self.refresh()

    def buy_click_upgrade(self):
        if self.score >= self.upgrade_cost:
            self.score -= self.upgrade_cost
            self.per_click += 1
            self.upgrade_cost = int(self.upgrade_cost * 1.65)
            self.refresh()

    def buy_auto_upgrade(self):
        if self.score >= self.auto_cost:
            self.score -= self.auto_cost
            self.auto_level += 1
            self.auto_cost = int(self.auto_cost * 1.8)
            self.refresh()

    def refresh(self):
        self.score_label.config(text=f"🪙 {self.score:,}".replace(",", " "))
        self.click_upgrade.config(
            text=f"+1 за клик  |  Цена: {self.upgrade_cost} монет"
        )
        self.auto_upgrade.config(
            text=f"Автокликер (+{self.auto_level + 1}/сек)  |  Цена: {self.auto_cost}"
        )
        self.click_upgrade.config(state="normal" if self.score >= self.upgrade_cost else "disabled")
        self.auto_upgrade.config(state="normal" if self.score >= self.auto_cost else "disabled")
        self.info_label.config(text=f"За клик: {self.per_click}    •    Автокликеры: {self.auto_level}")

    def auto_tick(self):
        if self.auto_level:
            self.score += self.auto_level
            self.refresh()
        self.root.after(1000, self.auto_tick)

    def reset(self):
        if messagebox.askyesno("Сброс", "Точно удалить весь прогресс?"):
            self.score = 0
            self.per_click = 1
            self.upgrade_cost = 25
            self.auto_level = 0
            self.auto_cost = 100
            self.refresh()
            self.save_game()

    def on_close(self):
        self.save_game()
        self.root.destroy()

if __name__ == "__main__":
    window = tk.Tk()
    app = Clicker(window)
    window.mainloop()
