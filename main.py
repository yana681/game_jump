import tkinter as tk
import random
WIDTH = 420
HEIGHT = 620
GRAVITY = 0.5
JUMP_POWER = -13
MOVE_SPEED = 6
PLAT_W = 84
PLAT_H = 14

root = tk.Tk()
root.title("Doodle mini")
root.resizable(False, False)
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack()

fon = tk.PhotoImage(file="images/fon.png")
cat = tk.PhotoImage(file="images/cat.png")
scale_fon_w = max(1, round(fon.width() / WIDTH))
scale_fon_h = max(1, round(fon.height() / HEIGHT))
fon = fon.subsample(scale_fon_w, scale_fon_h)
scale_cat = max(1, round(cat.height() / 55))
cat = cat.subsample(scale_cat, scale_cat)

x = WIDTH // 2
y = 565
speed_y = JUMP_POWER
score = 0
game_over = False
left = False
right = False
def make_platforms():
    p = [[x - PLAT_W // 2, 565, PLAT_W, PLAT_H]]
    for i in range(1, 7):
        px = random.randint(0, WIDTH - PLAT_W)
        py = 565 - i * 90
        p.append([px, py, PLAT_W, PLAT_H])
    return p

platforms = make_platforms()

def key_down(event):
    global left, right
    if event.keysym in ("Left", "a", "A"):
        left = True
    elif event.keysym in ("Right", "d", "D"):
        right = True

def key_up(event):
    global left, right
    if event.keysym in ("Left", "a", "A"):
        left = False
    elif event.keysym in ("Right", "d", "D"):
        right = False

def restart(event):
    global x, y, speed_y, score, game_over, platforms
    if game_over:
        x = WIDTH // 2
        y = 565
        speed_y = JUMP_POWER
        score = 0
        game_over = False
        platforms = make_platforms()

root.bind("<KeyPress>", key_down)
root.bind("<KeyRelease>", key_up)
canvas.bind("<Button-1>", restart)
def update():
    global x, y, speed_y, score, game_over
    if not game_over:
        if left:
            x -= MOVE_SPEED
        if right:
            x += MOVE_SPEED
        if x > WIDTH:
            x = 0
        elif x < 0:
            x = WIDTH

        old_y = y
        speed_y += GRAVITY
        y += speed_y

        if speed_y > 0:
            for p in platforms:
                px, py, pw, ph = p

                in_width = (x + 15 > px) and (x - 15 < px + pw)
                crossed_top = (old_y <= py) and (y >= py)

                if in_width and crossed_top:
                    y = py
                    speed_y = JUMP_POWER
        if y < 250:
            diff = 250 - y
            score += int(diff)
            y = 250

            for p in platforms:
                p[1] += diff
                if p[1] > HEIGHT:
                    p[0] = random.randint(0, WIDTH - PLAT_W)
                    p[1] = -PLAT_H

        if y - cat.height() > HEIGHT:
            game_over = True

    canvas.delete("all")

    canvas.create_image(WIDTH // 2, HEIGHT // 2, image=fon)

    for p in platforms:
        px, py, pw, ph = p
        canvas.create_rectangle(
            px, py, px + pw, py + ph,
            fill="#c4b5fd",
            outline="white",
            width=2
        )

    canvas.create_image(x, y, image=cat, anchor="s")

    canvas.create_text(
        60, 25,
        text=f"Счёт: {score}",
        fill="black",
        font=("Arial", 16, "bold")
    )

    if game_over:
        canvas.create_rectangle(
            60, 230, WIDTH - 60, 410,
            fill="#2e1065",
            outline="#c4b5fd",
            width=3
        )

        canvas.create_text(
            WIDTH // 2, 275,
            text="УПАЛ!",
            fill="#f472b6", 
            font=("Arial", 28, "bold")
        )
        canvas.create_text(
            WIDTH // 2, 330,
            text=f"Очки: {score}",
            fill="white",
            font=("Arial", 16)
        )
        canvas.create_text(
            WIDTH // 2, 370,
            text="Нажми мышкой, чтобы начать заново",
            fill="white",
            font=("Arial", 10)
        )

    root.after(20, update)


update()
root.mainloop()