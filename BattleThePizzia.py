import random
board_size = 5
board = []
lives = 10

for x in range(board_size):
    board.append(["O"]*board_size)

def print_board(board):
    for row in board:
        print(" ".join(row))

target_row = random.randint(0, board_size -1)
target_collumn = random.randint(0, board_size -1)

while lives > 0:
    print_board(board)
    print (f"you have {lives} chances left.")
    guess_collunm = int(input(f"guess a collunm 0 to {board_size-1}"))
    guess_rows = int(input(f"guess a rows 0 to {board_size-1}"))
    if guess_rows == target_row and guess_collunm == target_collumn:
        print ("YOU WIN!!!")
        break
    else:
        if (guess_rows < 0 or guess_rows > board_size-1) or (guess_collunm < 0 or guess_rows > board_size-1):
            print(f"guess between 0 and {board_size-1}!")
        elif board[guess_rows] [guess_collunm] == "x":
            print("already guessed that!")
        elif guess_rows == target_row:
            print ("wrong!but right row")
            lives -= 1
            board[guess_rows][guess_collunm] = "x"
        elif guess_collunm == target_collumn:
            print ("wrong!but right collunm")
            lives -= 1
            board[guess_rows][guess_collunm] = "x"
        else:
            print ("incorect awnser!")
            lives -= 1
            board[guess_rows][guess_collunm] = "x"
if lives == 0:
    print (f"you lost.the target was at {target_collumn}, {target_row}")