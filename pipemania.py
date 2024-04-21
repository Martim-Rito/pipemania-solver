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



def hasTopConnection(piece:str) -> bool:
    topConnectedPieces = ['FC', 'BC', 'BE', 'BD', 'VC', 'VD', 'LV']
    for p in topConnectedPieces:
        if p == piece:
            return True
    return False

def hasBottomConnection(piece:str) -> bool:
    bottomConnectedPieces = ['FB', 'BB', 'BE', 'BD', 'VB', 'VE', 'LV']
    for p in bottomConnectedPieces:
        if piece == p:
            return True
    return False
    
def hasRightConnection(piece:str) -> bool:
    rightConnectedPieces = ['FD', 'BC', 'BB', 'BD', 'VB', 'VD', 'LH']
    for p in rightConnectedPieces:
        if piece == p:
            return True
    return False
    
def hasLeftConnection(piece:str) -> bool:
    leftConnectedPieces = ['FE', 'BC', 'BB', 'BE', 'VC', 'VE', 'LH']
    for p in leftConnectedPieces:
        if piece == p:
            return True
    return False



def canConnectTopBottom(topPiece: str, bottomPiece: str) -> bool:
    return hasBottomConnection(topPiece) and hasTopConnection(bottomPiece)


def canConnectLeftRight(leftPiece: str, rightPiece: str) -> bool:
    return hasLeftConnection(rightPiece) and hasRightConnection(leftPiece)

def convertRowAndColInGraphIdx(row:int, col:int, boardSize:int) -> int:
    return boardSize * row + col


def convertBoardToGraph(board: Board):
    adjList = [[] for _ in range(board.n ** 2)]
    for row in range(board.n):
        for col in range(board.n):
            idxAdjList = convertRowAndColInGraphIdx(row,col, board.n)
            hrzAdjPieces = board.adjacent_horizontal_values(row, col)
            vrtAdjPieces = board.adjacent_vertical_values(row, col)
            if(hrzAdjPieces[0] != "" and canConnectLeftRight(hrzAdjPieces[0], board.grade[row][col])):   
                adjList[idxAdjList].append(convertRowAndColInGraphIdx(row, col - 1, board.n)) 
            
            if(hrzAdjPieces[1] != "" and canConnectLeftRight(board.grade[row][col], hrzAdjPieces[1])):
                adjList[idxAdjList].append(convertRowAndColInGraphIdx(row, col + 1, board.n))      
                             
            if(vrtAdjPieces[0] != "" and canConnectTopBottom(vrtAdjPieces[0], board.grade[row][col])):   
                adjList[idxAdjList].append(convertRowAndColInGraphIdx(row - 1, col, board.n)) 

            if(vrtAdjPieces[1] != "" and canConnectTopBottom( board.grade[row][col], vrtAdjPieces[1])):   
                adjList[idxAdjList].append(convertRowAndColInGraphIdx(row + 1, col, board.n)) 
    
    return adjList


def goal_test(board: Board) -> bool:
    adjList = convertBoardToGraph(board)
    print(adjList)
    return False
    



board = Board.parse_instance()
board.print_grade()

goal_test(board)



