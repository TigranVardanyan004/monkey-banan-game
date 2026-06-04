import random
import sys
import os

try:
    import msvcrt
    def getch():
        return msvcrt.getch().decode('utf-8')
except ImportError:
    import tty
    import termios
    def getch():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

length = int(input("Enter length: "))
width = int(input("Enter width: "))
lives = int(input("Enter lives: "))

monkey = "🐵"
food = "🍌"

monkey_row = random.randint(0, length)
monkey_col = random.randint(0, width)
food_row = random.randint(0, length)
food_col = random.randint(0, width)

score = 0

while True:
    os.system('clear' if os.name != 'nt' else 'cls')
    
    print(f"Score: {score}  |  Lives: {lives}")
    
    for i in range(length + 1):
        for j in range(width + 1):
            if i == monkey_row and j == monkey_col:
                print(monkey, end=" ")
            elif i == food_row and j == food_col:
                print(food, end=" ")
            else:
                print("*", end=" ")
        print()
    
    step = getch().lower() 
    
    if step == "q":
        break       
    
    prev_row = monkey_row
    prev_col = monkey_col

    if step == "w":
        monkey_row -= 1
    elif step == "s":
        monkey_row += 1
    elif step == "a":
        monkey_col -= 1
    elif step == "d":
        monkey_col += 1
        
    if monkey_row < 0 or monkey_row > length or monkey_col < 0 or monkey_col > width:
        lives -= 1
        monkey_row = prev_row
        monkey_col = prev_col
        
        if lives <= 0:
            os.system('clear' if os.name != 'nt' else 'cls')
            print(f"GAME OVER! \nFinal Score: {score}")
            break

    if monkey_row == food_row and monkey_col == food_col:
        score += 1
        food_row = random.randint(0, length)
        food_col = random.randint(0, width)