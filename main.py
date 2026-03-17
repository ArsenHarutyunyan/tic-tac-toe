import os


class Cell:
    def __init__(self, number):
        self.number = number
        self.value = " "

    def is_free(self):
        return self.value == " "


class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol


class HumanPlayer(Player):
    def get_move(self, board):
        while True:
            move = input("Enter the cell number: ")
            if not move.isdigit():
                print("Enter a number from 1 to 9.")
                continue
            move = int(move)
            if move < 1 or move > 9:
                print("Enter a number from 1 to 9.")
                continue
            if not board.cells[move - 1].is_free():
                print("This cell is already taken.")
                continue
            return move


class ComputerPlayer(Player):
    def __init__(self, name, symbol, human_symbol):
        super().__init__(name, symbol)
        self.human_symbol = human_symbol

    def get_move(self, board):
        for move in board.get_free_cells():
            board.make_move(move, self.symbol)
            if board.check_winner(self.symbol):
                board.undo_move(move)
                return move
            board.undo_move(move)

        for move in board.get_free_cells():
            board.make_move(move, self.human_symbol)
            if board.check_winner(self.human_symbol):
                board.undo_move(move)
                return move
            board.undo_move(move)

        if 5 in board.get_free_cells():
            return 5

        for move in [1, 3, 7, 9]:
            if move in board.get_free_cells():
                return move

        return board.get_free_cells()[0]


class Board:
    def __init__(self):
        self.cells = [Cell(i) for i in range(1, 10)]

    def show(self):
        print()
        for i in range(0, 9, 3):
            row = []
            for j in range(i, i + 3):
                if self.cells[j].is_free():
                    row.append(str(self.cells[j].number))
                else:
                    row.append(self.cells[j].value)
            print(" | ".join(row))
            if i < 6:
                print("--+---+--")
        print()

    def make_move(self, cell_number, symbol):
        if cell_number < 1 or cell_number > 9:
            return False
        cell = self.cells[cell_number - 1]
        if not cell.is_free():
            return False
        cell.value = symbol
        return True

    def undo_move(self, cell_number):
        self.cells[cell_number - 1].value = " "

    def check_winner(self, symbol):
        win_positions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for pos in win_positions:
            if all(self.cells[p].value == symbol for p in pos):
                return True
        return False

    def is_full(self):
        return all(not cell.is_free() for cell in self.cells)

    def get_free_cells(self):
        return [cell.number for cell in self.cells if cell.is_free()]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


human_name = input("Enter your name: ")
human = HumanPlayer(human_name, "X")
computer = ComputerPlayer("Computer", "O", human.symbol)

board = Board()
current_player = human

while True:
    clear_screen()
    board.show()
    print(f"{current_player.name}'s turn ({current_player.symbol})")

    move = current_player.get_move(board)
    board.make_move(move, current_player.symbol)

    clear_screen()
    board.show()

    if current_player == computer:
        print(f"Computer chose cell {move}")

    if board.check_winner(current_player.symbol):
        print(f"{current_player.name} wins!")
        break

    if board.is_full():
        print("It's a draw!")
        break

    if current_player == human:
        current_player = computer
    else:
        current_player = human
