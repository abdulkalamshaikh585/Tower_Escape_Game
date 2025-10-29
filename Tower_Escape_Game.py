import tkinter as tk
import random

# ---------------- Game Setup ----------------
root = tk.Tk()
root.title("🚀 Emoji Tower Escape - Hardcore Mode")
root.geometry("400x600")
root.resizable(False, False)

canvas = tk.Canvas(root, width=400, height=600)
canvas.pack()

# ---------------- Background ----------------
sky_color = "#87CEEB"
ground_color = "#228B22"
canvas.create_rectangle(0, 0, 400, 600, fill=sky_color, outline="")
canvas.create_rectangle(0, 580, 400, 600, fill=ground_color, outline="")

# ---------------- Clouds ----------------
clouds = []
for _ in range(5):
    x = random.randint(0, 400)
    y = random.randint(50, 200)
    cloud = canvas.create_oval(x, y, x+100, y+50, fill="#FFFFFF", outline="")
    clouds.append(cloud)

def move_clouds():
    for cloud in clouds:
        canvas.move(cloud, -0.5, 0)
        x1, y1, x2, y2 = canvas.coords(cloud)
        if x2 < 0:
            canvas.move(cloud, 400 + 100, 0)
    if game_running:
        root.after(50, move_clouds)

# ---------------- Player ----------------
player = canvas.create_text(200, 550, text="🚀", font=("Arial", 30))
player_speed = 15

# ---------------- Score ----------------
score = 0
score_text = canvas.create_text(60, 30, text=f"Score: {score}", font=("Arial", 16, "bold"), fill="white")

# ---------------- Game Variables ----------------
obstacles = []
powerups = []
game_speed = 40  # start faster
difficulty_counter = 0
game_running = True

# ---------------- Functions ----------------
def move_player(event):
    if not game_running:
        return
    px, py = canvas.coords(player)
    if event.keysym == "Left" and px > 20:
        canvas.move(player, -player_speed, 0)
    elif event.keysym == "Right" and px < 380:
        canvas.move(player, player_speed, 0)

def create_obstacle():
    if not game_running:
        return
    # Spawn 1-2 obstacles at once for danger
    for _ in range(random.randint(1,2)):
        x_pos = random.randint(50, 350)
        obs_type = random.choice(["🔥", "💀", "🟫", "🌑"])
        color = random.choice(["#FF4500", "#8B0000", "#FF6347", "#800080"])
        obs = canvas.create_text(x_pos, 0, text=obs_type, font=("Arial", 30), fill=color)
        obstacles.append(obs)
    root.after(random.randint(700, 1200), create_obstacle)

def create_powerup():
    if not game_running:
        return
    if random.randint(1, 10) > 8:  # rarer power-ups
        x_pos = random.randint(50, 350)
        pu = canvas.create_text(x_pos, 0, text="💎", font=("Arial", 25), fill="#00FFFF")
        powerups.append(pu)
    root.after(random.randint(7000, 12000), create_powerup)

def update_game():
    global score, game_speed, difficulty_counter, game_running
    if not game_running:
        return

    # Move obstacles
    for obs in obstacles[:]:
        dx = random.choice([-1,0,1])  # random side movement for danger
        canvas.move(obs, dx, 12)  # faster falling
        px, py = canvas.coords(player)
        ox, oy = canvas.coords(obs)
        if abs(px - ox) < 20 and abs(py - oy) < 20:
            game_over()
            return
        if oy > 580:
            canvas.delete(obs)
            obstacles.remove(obs)
            score += 1
            canvas.itemconfig(score_text, text=f"Score: {score}")
            difficulty_counter += 1

    # Move power-ups
    for pu in powerups[:]:
        canvas.move(pu, 0, 10)
        px, py = canvas.coords(player)
        ux, uy = canvas.coords(pu)
        if abs(px - ux) < 20 and abs(py - uy) < 20:
            score += 5
            canvas.itemconfig(score_text, text=f"Score: {score}")
            canvas.delete(pu)
            powerups.remove(pu)
        elif uy > 580:
            canvas.delete(pu)
            powerups.remove(pu)

    # Increase difficulty dynamically
    if difficulty_counter >= 5:  # increase more often
        if game_speed > 5:
            game_speed -= 2
        difficulty_counter = 0

    root.after(game_speed, update_game)

def game_over():
    global game_running
    game_running = False
    canvas.create_text(200, 300, text="💥 GAME OVER 💥", font=("Arial", 30, "bold"), fill="#FF0000")

def restart_game():
    global obstacles, powerups, score, game_speed, difficulty_counter, game_running
    for obs in obstacles:
        canvas.delete(obs)
    for pu in powerups:
        canvas.delete(pu)
    obstacles.clear()
    powerups.clear()
    score = 0
    canvas.itemconfig(score_text, text=f"Score: {score}")
    game_speed = 40
    difficulty_counter = 0
    game_running = True
    canvas.coords(player, 200, 550)
    create_obstacle()
    create_powerup()
    update_game()
    move_clouds()

def exit_game():
    root.destroy()

# ---------------- Buttons ----------------
restart_btn = tk.Button(root, text="Restart", font=("Arial", 12, "bold"), bg="#90ee90", command=restart_game)
restart_btn.place(x=300, y=20)

exit_btn = tk.Button(root, text="Exit", font=("Arial", 12, "bold"), bg="#ff7f7f", command=exit_game)
exit_btn.place(x=200, y=20)

# ---------------- Key Bind ----------------
root.bind("<Left>", move_player)
root.bind("<Right>", move_player)

# ---------------- Start Game ----------------
create_obstacle()
create_powerup()
update_game()
move_clouds()
root.mainloop()
