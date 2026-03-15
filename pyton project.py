import random
def prepare_board():
    return [" " for _ in range(9)]


def print_board(board):
    print("\nBoard:")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i + 1]} | {board[i + 2]} ")
        if i < 6:
            print("-----------")


def check_winner(board, symbol):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == symbol:
            return True
    return False


def get_move(board, player_name, symbol):
    while True:
        try:
            move = input(f"\n{player_name} ({symbol}), enter your move (0-8) or 'R' to restart: ")
            if move.lower() == 'r':
                return 'r'

            move = int(move)
            if move < 0 or move > 8:
                raise ValueError("Index out of range")
            if board[move] != " ":
                print("This place is already taken! Try again.")
                continue
            return move
        except ValueError:
            print("Oops! Invalid input. Please enter a number between 0-8.")


def play_game():
    print("\n--- Welcome to Tic-Tac-Toe! ---")

    p1_name = input("Enter Player 1 name: ")
    p2_name = input("Enter Player 2 name: ")

    p1_symbol = input(f"{p1_name}, choose your symbol (X/O) or press Enter for random: ").upper()
    if p1_symbol not in ['X', 'O']:
        p1_symbol = random.choice(['X', 'O'])
        print(f"Randomly assigned {p1_symbol} to {p1_name}")

    p2_symbol = 'O' if p1_symbol == 'X' else 'X'
    print(f"{p2_name} will be: {p2_symbol}")

    board = prepare_board()
    current_turn = 0
    players = [(p1_name, p1_symbol), (p2_name, p2_symbol)]

    for turn in range(9):
        print_board(board)
        name, symbol = players[current_turn]

        move = get_move(board, name, symbol)
        if move == 'r':
            return 'r'

        board[move] = symbol

        if check_winner(board, symbol):
            print_board(board)
            print(f"\nCongratulations! {name} WON! 🏆")
            return 'finished'

        current_turn = 1 - current_turn

    print_board(board)
    print("\nIt's a TIE! 🤝")
    return 'finished'


def start_game():
    while True:
        result = play_game()
        if result != 'r':
            user_input = input("\nPress any key to play again, or 'Q' to quit: ").lower()
            if user_input == 'q':
                print("Goodbye!")
                break


if __name__ == '__main__':
    start_game()