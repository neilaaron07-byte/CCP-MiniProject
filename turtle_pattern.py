import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# for each tast we have defined the XP points a player can earn. 
tasks = {
    "Chapter Reading": 10,
    "Assignment": 15,
    "Coding Practice": 20,
    "Revision": 12,
    "Mock Test": 25
}

task_display = [f"{k} (+{v} XP)" for k, v in tasks.items()]
players = {}

# ------------------ PLAYER ------------------
class Player:
    def __init__(self, name):
        self.name, self.xp, self.streak = name, 0, 0
        self.level = 1

    def update(self):
        self.level = self.xp // 50 + 1

# ------------------ HELPERS ------------------
def get_task(display):
    return display.split(" (+")[0]

def update_dropdowns():
    names = list(players)
    for c in [combo_player, combo_b1, combo_b2]:
        c["values"] = names

def refresh():
    leaderboard.delete("1.0", tk.END)
    sorted_p = sorted(players.values(), key=lambda x: x.xp, reverse=True)

    for i, p in enumerate(sorted_p, 1):
        leaderboard.insert(tk.END, f"{i}. {p.name} | XP:{p.xp} | Lv:{p.level}\n")

    update_chart()

def add_player():
    name = entry.get().strip()
    if not name:
        return messagebox.showerror("Error", "Enter name")
    if name in players:
        return messagebox.showwarning("Warning", "Exists")

    players[name] = Player(name)
    update_dropdowns()
    refresh()
    entry.delete(0, tk.END)

def complete_task():
    name, task_d = combo_player.get(), combo_task.get()
    if not name or not task_d:
        return

    task = get_task(task_d)
    p = players[name]

    xp = tasks[task] + (5 if p.streak >= 3 else 0)
    p.xp += xp
    p.streak += 1
    p.update()

    refresh()

def show_stats():
    name = combo_player.get()
    if not name: return
    p = players[name]
    messagebox.showinfo("Stats",
        f"{p.name}\nXP:{p.xp}\nLevel:{p.level}\nStreak:{p.streak}"
    )

def study_battle():
    p1, p2 = combo_b1.get(), combo_b2.get()
    if not p1 or not p2 or p1 == p2:
        return messagebox.showerror("Error", "Invalid players")

    t1, t2 = get_task(combo_bt1.get()), get_task(combo_bt2.get())
    h1, m1 = int(combo_bh1.get()), int(combo_bm1.get())
    h2, m2 = int(combo_bh2.get()), int(combo_bm2.get())

    score1 = tasks[t1] + ((h1*60 + m1)//6)
    score2 = tasks[t2] + ((h2*60 + m2)//6)

    for name, score in [(p1, score1), (p2, score2)]:
        p = players[name]
        p.xp += score
        p.streak += 1
        p.update()

    winner = p1 if score1 > score2 else p2 if score2 > score1 else None
    if winner:
        players[winner].xp += 10

    refresh()

    messagebox.showinfo("Battle",
        f"{p1}: {score1} XP\n{p2}: {score2} XP\nWinner: {winner or 'Draw'}"
    )

def update_chart():
    ax.clear()
    if players:
        sp = sorted(players.values(), key=lambda x: x.xp, reverse=True)
        ax.bar([p.name for p in sp], [p.xp for p in sp])
    ax.set_title("Leaderboard")
    canvas.draw()

# ------------------ GUI ------------------
root = tk.Tk()
root.title("StudyQuest Arena")
root.geometry("950x650")

tk.Label(root, text="StudyQuest Arena", font=("Arial", 18, "bold")).pack()

# Add Player
f1 = tk.Frame(root); f1.pack(pady=5)
entry = tk.Entry(f1); entry.pack(side="left")
tk.Button(f1, text="Add", command=add_player).pack(side="left")

# Task
f2 = tk.LabelFrame(root, text="Study Task"); f2.pack(fill="x", pady=5)
combo_player = ttk.Combobox(f2, state="readonly"); combo_player.grid(row=0, column=0)
combo_task = ttk.Combobox(f2, values=task_display, state="readonly"); combo_task.grid(row=0, column=1)
tk.Button(f2, text="Do Task", command=complete_task).grid(row=0, column=2)
tk.Button(f2, text="Stats", command=show_stats).grid(row=0, column=3)

# Battle
f3 = tk.LabelFrame(root, text="Battle"); f3.pack(fill="x", pady=5)

combo_b1 = ttk.Combobox(f3, state="readonly"); combo_b1.grid(row=0, column=0)
combo_bt1 = ttk.Combobox(f3, values=task_display, state="readonly"); combo_bt1.grid(row=0, column=1)
combo_bh1 = ttk.Combobox(f3, values=[0,1,2,3,4,5], width=3); combo_bh1.grid(row=0, column=2)
combo_bm1 = ttk.Combobox(f3, values=[0,15,30,45], width=3); combo_bm1.grid(row=0, column=3)

combo_b2 = ttk.Combobox(f3, state="readonly"); combo_b2.grid(row=1, column=0)
combo_bt2 = ttk.Combobox(f3, values=task_display, state="readonly"); combo_bt2.grid(row=1, column=1)
combo_bh2 = ttk.Combobox(f3, values=[0,1,2,3,4,5], width=3); combo_bh2.grid(row=1, column=2)
combo_bm2 = ttk.Combobox(f3, values=[0,15,30,45], width=3); combo_bm2.grid(row=1, column=3)

tk.Button(f3, text="Battle", command=study_battle).grid(row=2, column=0, columnspan=4)

# Bottom
bottom = tk.Frame(root); bottom.pack(fill="both", expand=True)

leaderboard = tk.Text(bottom, width=30)
leaderboard.pack(side="left", fill="both", expand=True)

fig, ax = plt.subplots()
canvas = FigureCanvasTkAgg(fig, master=bottom)
canvas.get_tk_widget().pack(side="right", fill="both", expand=True)

root.mainloop()