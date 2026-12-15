# 🎮 Tic-Tac-Toe

A command-line Tic-Tac-Toe game built using Python, where a human player competes against a computer opponent.

## 📌 About the Project

This project is a Python implementation of the classic Tic-Tac-Toe game. The player takes the role of **X**, while the computer plays as **O**.

The game runs in the terminal and features a computer opponent that can identify its immediate winning opportunities, block the player's immediate winning moves, and prioritise strategic positions on the board.

## ✨ Features

- Interactive command-line gameplay.
- Human vs Computer mode.
- Input validation to prevent invalid moves.
- Detection of winning combinations and draws.
- Computer move selection with basic strategic logic.
- Modular code structure using separate functions.
- Unit testing with `pytest`.

## 🛠️ Technologies Used

- Python 
- pytest

## 📂 Project Structure

```text
Tic-Tac-Toe/
│
├── LICENSE
├── README.md
├── project.py
├── requirements.txt
└── test_project.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aditiquasar/Tic-Tac-Toe
```

### 2. Navigate to the project directory

```bash
cd Tic-Tac-Toe
```

### 3. Install the required dependency

```bash
pip install -r requirements.txt
```

## ▶️ How to Play

### 1. Start the game

Run the following command in your terminal:

```bash
python project.py
```

### 2. Understand the game board

The board contains nine positions, numbered from **1 to 9**:

```text
 1 | 2 | 3
-----------
 4 | 5 | 6
-----------
 7 | 8 | 9
```

### 3. Make your move

- You play as **X**.
- The computer plays as **O**.
- Enter a number between **1 and 9** to select your desired position.
- The selected position must be empty.
- The computer automatically makes its move after yours.

### 4. Winning the game

The objective is to get three of your symbols in a row:

- Horizontally
- Vertically
- Diagonally

The game ends when either the player or computer wins, or when all nine positions are occupied and the game results in a draw.

## 🧠 Computer Opponent Logic

The computer follows a basic move-selection strategy:

1. Checks whether it can win with its next move.
2. Blocks the player's immediate winning opportunity.
3. Prioritises the centre position.
4. Checks available corners.
5. Selects an available edge if no higher-priority move is available.

This provides a basic strategic opponent rather than an unbeatable AI.

## 🧪 Running Tests

The project includes unit tests written using `pytest`.

To run the tests, execute:

```bash
pytest test_project.py
```

## 🎯 Learning Outcomes

Through this project, I practised:

- Functions and modular programming
- Two-dimensional lists
- Loops and conditional statements
- Input validation
- Basic game logic and problem-solving
- Writing and running unit tests using `pytest`

## 👩‍💻 Author

Created as a Python project while learning programming and strengthening problem-solving skills.

