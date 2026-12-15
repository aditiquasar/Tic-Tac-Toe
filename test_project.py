import project


def test_make_move():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    assert project.make_move(board, 1, "X") == True
    assert board[0][0] == "X"


def test_make_move_occupied():
    board = [
        ["X", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    assert project.make_move(board, 1, "O") == False
    assert board[0][0] == "X"


def test_check_winner():
    board = [
        ["X", "X", "X"],
        [" ", "O", " "],
        ["O", " ", " "]
    ]

    assert project.check_winner(board) == "X"


def test_no_winner():
    board = [
        ["X", "O", "X"],
        ["O", "X", "O"],
        ["O", "X", "O"]
    ]

    assert project.check_winner(board) is None


def test_find_winning_move():
    board = [
        ["X", "X", " "],
        ["O", " ", " "],
        [" ", "O", " "]
    ]

    assert project.find_winning_move(board, "X") == 3

    # Check that the original board remains unchanged
    assert board[0][2] == " "


def test_find_no_winning_move():
    board = [
        ["X", "O", "X"],
        ["O", "X", "O"],
        ["O", "X", " "]
    ]

    assert project.find_winning_move(board, "X") is None