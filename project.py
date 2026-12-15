
def main():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    print("Welcome to Tic-Tac-Toe!")
    print_board(board)

    while True:
        player_move(board)
        print_board(board)

        if check_winner(board) == "X":
            print("Congratulations! You won!")
            break

        if all(cell != " " for row in board for cell in row):
            print("It's a draw!")
            break

        computer_move(board)
        print_board(board)

        if check_winner(board) == "O":
            print("Computer wins!")
            break

        if all(cell != " " for row in board for cell in row):
            print("It's a draw!")
            break


def print_board(board):
    for i, row in enumerate(board):
        display_row = []

        for j, cell in enumerate(row):
            if cell == " ":
                display_row.append(str(i * 3 + j + 1))
            elif cell == "X":
                display_row.append("❌")
            else:
                display_row.append("⭕")

        print(" | ".join(display_row))

        if i < len(board) - 1:
            print("-----------")


def make_move(board, position, player):
    row = (position - 1) // 3
    column = (position - 1) % 3

    if board[row][column] == " ":
        board[row][column] = player
        return True
    else:
        return False


def check_winner(board):
    winning_combinations = [
        # Rows
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],

        # Columns
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],

        # Diagonals
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)]
    ]

    for combination in winning_combinations:
        a, b, c = combination

        if (board[a[0]][a[1]] == board[b[0]][b[1]]
                == board[c[0]][c[1]] != " "):
            return board[a[0]][a[1]]

    return None


def find_winning_move(board, symbol):
    for position in range(1, 10):
        row = (position - 1) // 3
        column = (position - 1) % 3

        if board[row][column] == " ":
            board[row][column] = symbol

            if check_winner(board) == symbol:
                board[row][column] = " "
                return position

            board[row][column] = " "

    return None


def player_move(board):
    print("Your turn (❌).")

    while True:
        try:
            position = int(input("Choose a position (1-9): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if position < 1 or position > 9:
            print("Invalid position. Choose a number between 1 and 9.")

        elif not make_move(board, position, "X"):
            print("That position is already taken. Try another.")

        else:
            break


def computer_move(board):
    # First: find a winning move for O
    position = find_winning_move(board, "O")

    # Second: block X from winning
    if position is None:
        position = find_winning_move(board, "X")

    # Third: choose an available position
    if position is None:
        for pos in [5, 1, 3, 7, 9, 2, 4, 6, 8]:
            row = (pos - 1) // 3
            column = (pos - 1) % 3

            if board[row][column] == " ":
                position = pos
                break

    if position is not None:
        make_move(board, position, "O")
        print("Computer chose:", position)


if __name__ == "__main__":
    main()
