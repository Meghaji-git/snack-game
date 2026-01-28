from tkinter import *
import random

# --- Constants ---
GAME_WIDTH = 600
GAME_HEIGHT = 500
SPACE_SIZE = 30
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
OBSTACLE_COLOR = "#808080" # Gray spots
BACKGROUND_COLOR = "#000000"

# --- Global Variables ---
score = 0
high_score = 0
direction = "down"
speed = 200
game_running = False
obstacles = [] # List to store obstacle coordinates

class Snake:
    def __init__(self):
        self.body_size = 3
        self.coordinates = [[0, 0]] * 3
        self.squares = []
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)

class Food:
    def __init__(self):
        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
            # Ensure food doesn't spawn on an obstacle
            if [x, y] not in obstacles:
                break
        self.coordinates = [x, y]
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")

def create_obstacles(num):
    global obstacles
    obstacles = []
    for _ in range(num):
        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
            # Don't spawn on snake start (0,0) or duplicate spots
            if [x, y] != [0,0] and [x, y] not in obstacles:
                break
        obstacles.append([x, y])
        canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=OBSTACLE_COLOR, tag="obstacle")

def start_game(level):
    global score, direction, game_running, speed
    
    num_obstacles = 0
    if level == "Easy":
        num_obstacles = 0
    elif level == "Medium":
        num_obstacles = 5
    elif level == "Hard":
        num_obstacles = 12
        
    score = 0
    direction = "down"
    game_running = True
    
    menu_frame.pack_forget()
    reset_button.pack_forget()
    label.config(text="Score:{}  High Score:{}".format(score, high_score))
    canvas.delete(ALL)
    
    create_obstacles(num_obstacles)
    snake = Snake()
    food = Food()
    next_turn(snake, food)

def next_turn(snake, food):
    if not game_running: return

    x, y = snake.coordinates[0]
    if direction == "up": y -= SPACE_SIZE
    elif direction == "down": y += SPACE_SIZE
    elif direction == "left": x -= SPACE_SIZE
    elif direction == "right": x += SPACE_SIZE
    
    snake.coordinates.insert(0, [x, y])
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score, high_score
        score += 1
        if score > high_score: high_score = score
        label.config(text="Score:{}  High Score:{}".format(score, high_score))
        canvas.delete("food")
        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collisions(snake):
        game_over()
    else:
        window.after(speed, next_turn, snake, food)

def check_collisions(snake):
    x, y = snake.coordinates[0]
    # Wall collision
    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True
    # Body collision
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    # Obstacle collision
    if [x, y] in obstacles:
        return True
    return False

# ... (rest of the change_direction, game_over, and UI code remains the same as previous)

def change_direction(new_direction):
    global direction
    if new_direction == 'left' and direction != 'right': direction = new_direction
    elif new_direction == 'right' and direction != 'left': direction = new_direction
    elif new_direction == 'up' and direction != 'down': direction = new_direction
    elif new_direction == 'down' and direction != 'up': direction = new_direction

def game_over():
    global game_running
    game_running = False
    canvas.delete("snake")
    canvas.delete("food")
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2 - 50,
                       font=("consolas", 70), text="GAME OVER", fill="red")
    reset_button.pack(pady=10)

def show_menu():
    canvas.delete(ALL)
    reset_button.pack_forget()
    menu_frame.pack(pady=20)
    label.config(text="Select Difficulty")

window = Tk()
window.title("Snake Game with Obstacles")
window.resizable(False, False)

label = Label(window, text="Select Difficulty", font=("consolas", 25))
label.pack()

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

menu_frame = Frame(window)
menu_frame.pack(pady=20)

Button(menu_frame, text="EASY", font=("consolas", 15), width=10, bg="#90EE90", command=lambda: start_game("Easy")).pack(side=LEFT, padx=10)
Button(menu_frame, text="MEDIUM", font=("consolas", 15), width=10, bg="#FFD700", command=lambda: start_game("Medium")).pack(side=LEFT, padx=10)
Button(menu_frame, text="HARD", font=("consolas", 15), width=10, bg="#FF4500", command=lambda: start_game("Hard")).pack(side=LEFT, padx=10)

reset_button = Button(window, text="RESTART", font=("consolas", 15), command=show_menu)

window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))

window.update()
screen_x = int((window.winfo_screenwidth()/2) - (window.winfo_width()/2))
screen_y = int((window.winfo_screenheight()/2) - (window.winfo_height()/2))
window.geometry(f"+{screen_x}+{screen_y}")

window.mainloop()