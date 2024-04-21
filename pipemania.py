from classes import Board
#from classes import PipeManiaState

def rotate180(piece: str) -> str:
    print(0)
    if piece[0] == 'L':
        if piece[1] == 'V':
            return piece[:-1] + 'H'
        if piece[1] == 'H':
            return piece[:-1] + 'V'
    
    if piece[1] == 'D':
        return piece[:-1] + 'E'
    if piece[1] == 'E':
        return piece[:-1] + 'D'
    if piece[1] == 'C':
        return piece[:-1] + 'B'
    if piece[1] == 'B':
        return piece[:-1] + 'C'

def rotate90Clock(piece: str) -> str:
    print(1)
    if piece[1] == 'D':
        return piece[:-1] + 'B'
    if piece[1] == 'E':
        return piece[:-1] + 'C'
    if piece[1] == 'C':
        return piece[:-1] + 'D'
    if piece[1] == 'B':
        return piece[:-1] + 'E'


def rotate90AntiClock(piece: str) -> str:
    print(2)
    if piece[1] == 'D':
        return piece[:-1] + 'C'
    if piece[1] == 'E':
        return piece[:-1] + 'B'
    if piece[1] == 'C':
        return piece[:-1] + 'E'
    else:
        return piece[:-1] + 'D'
    

def rotate(piece: str, action: int) -> str:

    if action == 0 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V' or piece[0] == 'L'):
        return rotate180(piece)
    if action == 1 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V'):
        return rotate90Clock(piece)
    if action == -1 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V'):
        return rotate90AntiClock(piece)
    print("Error, the action is invalid")


def result(board: Board, row: int, col: int, action: int) -> Board:
    board.grade[row][col] = rotate(board.grade[row][col], action)
    return board



board = Board.parse_instance()
board.print_grade()

s1 = result(board, 0, 0, 0)
s1.print_grade()
s2 = result(board, 0, 1, 1)
s2.print_grade()
s3 = result(board, 2, 2, -1)
s3.print_grade()
s4 = result(board, 1, 2, 0)
s4.print_grade()
s5 = result(board, 1, 0, -1)
s5.print_grade()
s6 = result(board, 2, 1, -1)
s6.print_grade()
s7 = result(board, 0, 0, -1)
s7.print_grade()
s8 = result(board, 2, 0, 0)
s8.print_grade()
s9 = result(board, 2, 1, 1)
s9.print_grade()
s10 = result(board, 2, 2,-1)
s10.print_grade()



