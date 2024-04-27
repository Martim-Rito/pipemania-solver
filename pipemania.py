from classes import Board
#from classes import PipeManiaState

def rotate180(piece: str) -> str:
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
    if piece[1] == 'D':
        return piece[:-1] + 'B'
    if piece[1] == 'E':
        return piece[:-1] + 'C'
    if piece[1] == 'C':
        return piece[:-1] + 'D'
    if piece[1] == 'B':
        return piece[:-1] + 'E'


def rotate90AntiClock(piece: str) -> str:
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
    resultBoardGrade = [[0 for _ in range(board.n)] for _ in range(board.n)]
    for i in range(board.n):
        for j in range(board.n):
            resultBoardGrade[i][j] = board.grade[i][j]
    resultBoard = Board(resultBoardGrade, board.n)
    resultBoard.grade[row][col] = rotate(board.grade[row][col], action)
    return resultBoard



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



def dfs(adjList, size):
    WHITE = 0
    GREY = 1
    BLACK = 2
    colors = []
    for i in range(size):
        colors.append(WHITE)

    return dfs_visit(adjList, 0, colors)
    


def dfs_visit(adj_list, node, colors):
    WHITE = 0
    GREY = 1
    BLACK = 2

    colors[node] = GREY

    for adj in adj_list[node]:
        if colors[adj] == WHITE:
            dfs_visit(adj_list, adj, colors)
    
    colors[node] = BLACK

    return colors
    

"""
Função que verifica se existe alguma peça presente no tabuleiro, tem uma ligação para fora do tabuleiro
"""    
def verifyNotConectedFronteer(board: Board) -> bool:
    for i in range(board.n):
        if hasLeftConnection(board.grade[i][0]):
            return False
        if hasRightConnection(board.grade[i][board.n-1]):
            return False
        if hasTopConnection(board.grade[0][i]):
            return False
        if hasBottomConnection(board.grade[board.n-1][i]):
            return False
    return True
            
    
def goal_test(board: Board) -> bool: 
    WHITE = 0
    adjList = convertBoardToGraph(board)
    colors = dfs(adjList, board.n ** 2)
    for color in colors:
        if color == WHITE:
            return False
    return verifyNotConectedFronteer(board)
    



board = Board.parse_instance()
board.print_grade()
print("Is goal?", goal_test(board))
s1 = result(board, 0, 1, 1)
s2 = result(board, 0, 1, 1)
s3 = result(board, 0, 2, 1)
s4 = result(board, 0, 2, 1)
s5 = result(board, 1, 0, 1)
s6 = result(board, 1, 1, 1)
s7 = result(board, 2, 0, -1) # anti-clockwise (exemplo de uso)
s8 = result(board, 2, 0, -1) # anti-clockwise (exemplo de uso)
s9 = result(board, 2, 1, 1)
s10 = result(board, 2, 1, 1)
s11 = result(board, 2, 2, 1)

# Verificar se foi atingida a solução

board.print_grade()
print("Is goal?", goal_test(s11))
print("Solution:")
s1.print_grade()
print("")
print("")
s2.print_grade
print("")
s11.print_grade()



