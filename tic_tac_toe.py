board = [" " for _ in range(9)]

def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

current_player = "X"

while True:
    print_board()

    try:
        position = int(input(f"Player {current_player}, enter position (1-9): "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if position < 1 or position > 9:
        print("Enter number between 1 and 9!")
        continue

    if board[position - 1] != " ":
        print("Position already taken!")
        continue
    if board[position - 1] != " ":
        print("Position already taken!")
        continue

    board[position - 1] = current_player

    # 🔥 CHECK WINNER
    if check_winner(current_player):
        print_board()
        print(f"🎉 Player {current_player} wins!")
        break

    # Switch player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"