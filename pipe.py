# pipe.py: Template para implementação do projeto de Inteligência Artificial 2023/2024.
# Devem alterar as classes e funções neste ficheiro de acordo com as instruções do enunciado.
# Além das funções e classes sugeridas, podem acrescentar outras que considerem pertinentes.

# Grupo 00:
# 00000 Nome1
# 00000 Nome2

import sys
from search import (
    Problem,
    Node,
    astar_search,
    breadth_first_tree_search,
    depth_first_tree_search,
    greedy_search,
    recursive_best_first_search,
)


class PipeManiaState:
    state_id = 0
    

    def __init__(self, board, minRow, minCol, totPossibleConnections, totalConnections):
        self.board = board
        self.id = PipeManiaState.state_id
        self.minRow = minRow
        self.minCol = minCol
        self.totPossibleConnections = totPossibleConnections
        self.totalConnections = totalConnections
        PipeManiaState.state_id += 1

    def __lt__(self, other):
        return self.id < other.id

    # TODO: outros metodos da classe


class Board:
    def __init__ (self, grade, n):
      self.grade = grade
      self.n = n

    def get_value(self, row: int, col: int) -> str:
        return self.grade[row][col]
        

    """ Devolve os valores imediatamente acima e abaixo,
    respectivamente. Devolve None se for fora do quadro"""
    def adjacent_vertical_values(self, row: int, col: int) -> (str, str):
        if row <= 0 or row > self.n: 
            aboveValue =  ""
        else:
            aboveValue = self.grade[row - 1][col]
        if row < -1 or row >= self.n - 1:
            belowValue = ""
        else: 
            belowValue = self.grade[row + 1][col]
        return (aboveValue, belowValue)


    """ Devolve os valores imediatamente à esquerda e à direita,
        respectivamente. Devolve None se for fora do quadro"""
    def adjacent_horizontal_values(self, row: int, col: int) -> (str, str):
        
        if col <= 0 or col > self.n:
            leftValue = ""
        else:
            leftValue = self.grade[row][col - 1]
        
        if col <= -2 or col >= self.n - 1:
            rightValue = ""
        else :
            rightValue = self.grade[row][col + 1]
        return (leftValue, rightValue)


    def print(self):
        for i in range(self.n):
            for j in range(self.n):
                if j != self.n - 1:
                    print(self.grade[i][j][:2], end='\t')
                else: 
                    print(self.grade[i][j][:2])


    @staticmethod
    def parse_instance():
        grade = []
        while True:
            try:
                text = input()
                line = text.strip().split("\t")  # Divide o input pelos tabs 
                if not line:  # Termina loop se linha estiver vazia
                    break
                grade.append(line)  
                
            except EOFError:  # Termina o loop se vir fim do ficheiro
                break
        board = Board(grade, len(grade))
        return board


class PipeMania(Problem):
    def __init__(self, board: Board):
        self.initial = PipeManiaState(board, board.n, board.n, 0, 0)
        
    def allActionsPiece(self,piece: str, row: int, col:int):
        if piece[0] == 'L':
            return [(row, col, 0)]
        else :
            return [(row, col, -1),(row, col, 0), (row, col, 1)]
        
    
    def actions(self, state: PipeManiaState):
        actions = []
        #Percorre todas as colunas da linha a seguir
        for i in range (state.minRow):
            for j in range(state.board.n):
                if len(state.board.get_value(i, j)) != 3: 
                    actions.extend(self.allActionsPiece(state.board.get_value(i, j), i, j))
        #Para o primeiro estado linha e coluna começa com -1,
        # não podemos aceder a essa linha -1, queremos só fazer o loop para as linhas seguintes
        if state.minRow != board.n: 
            #Percorre as colunas do resto da linha
            for col in range(state.minCol):
                if len(state.board.get_value(state.minRow, col)) != 3:
                    actions.extend(self.allActionsPiece(state.board.get_value(state.minRow, col),
                    state.minRow, col))
        return actions

        


    def rotate180(self, piece: str) -> str:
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

    def rotate90Clock(self, piece: str) -> str:
        if piece[1] == 'D':
            return piece[:-1] + 'B'
        if piece[1] == 'E':
            return piece[:-1] + 'C'
        if piece[1] == 'C':
            return piece[:-1] + 'D'
        if piece[1] == 'B':
            return piece[:-1] + 'E'

    def rotate90AntiClock(self, piece: str) -> str:
        if piece[1] == 'D':
            return piece[:-1] + 'C'
        if piece[1] == 'E':
            return piece[:-1] + 'B'
        if piece[1] == 'C':
            return piece[:-1] + 'E'
        else:
            return piece[:-1] + 'D'
        
    def rotate(self, piece: str, action: int) -> str:

        if action == 0 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V' or piece[0] == 'L'):
            return self.rotate180(piece)
        if action == 1 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V'):
            return self.rotate90Clock(piece)
        if action == -1 and (piece[0] == 'F' or piece[0] == 'B' or piece[0] == 'V'):
            return self.rotate90AntiClock(piece)
        print("Error, the action is invalid")

    def minIndex(self, row1:int, col1:int, row2:int, col2:int) -> (int, int):
        if row1 < row2 or ((row1 == row2) and (col1 < col2)):
            return (row1, col1)
        return (row2, col2)

    def result(self, state: PipeManiaState, action):
        row = action[0]
        col = action[1]
        typeOfAction = action[2]
        board = state.board
        connectionsPieceBefore = self.totalConnectionsPiece(board, row, col)
        resultBoardGrade = [[0 for _ in range(board.n)] for _ in range(board.n)]
        for i in range(board.n):
            for j in range(board.n):
                resultBoardGrade[i][j] = board.grade[i][j]
        resultBoard = Board(resultBoardGrade, board.n)
        resultBoard.grade[row][col] = self.rotate(board.grade[row][col], typeOfAction)

        (newMinRow, newMinCol) = self.minIndex(row, col, state.minRow, state.minCol)

        boardConnectionsAfter = state.totalConnections - connectionsPieceBefore + self.totalConnectionsPiece(resultBoard, row, col)

        return PipeManiaState(resultBoard, newMinRow, newMinCol, state.totPossibleConnections, boardConnectionsAfter)


    def hasTopConnection(self, piece:str) -> bool:
        topConnectedPieces = ['FC', 'BC', 'BE', 'BD', 'VC', 'VD', 'LV']
        for p in topConnectedPieces:
            if p in piece:
                return True
        return False

    def hasBottomConnection(self, piece:str) -> bool:
        bottomConnectedPieces = ['FB', 'BB', 'BE', 'BD', 'VB', 'VE', 'LV']
        for p in bottomConnectedPieces:
            if p in piece:
                return True
        return False
        
    def hasRightConnection(self, piece:str) -> bool:
        rightConnectedPieces = ['FD', 'BC', 'BB', 'BD', 'VB', 'VD', 'LH']
        for p in rightConnectedPieces:
            if p in piece:
                return True
        return False
        
    def hasLeftConnection(self, piece:str) -> bool:
        leftConnectedPieces = ['FE', 'BC', 'BB', 'BE', 'VC', 'VE', 'LH']
        for p in leftConnectedPieces:
            if p in piece:
                return True
        return False

    def canConnectTopBottom(self, topPiece: str, bottomPiece: str) -> bool:
        return self.hasBottomConnection(topPiece) and self.hasTopConnection(bottomPiece)

    def canConnectLeftRight(self, leftPiece: str, rightPiece: str) -> bool:
        return self.hasLeftConnection(rightPiece) and self.hasRightConnection(leftPiece)

    def convertRowAndColInGraphIdx(self, row:int, col:int, boardSize:int) -> int:
        return boardSize * row + col

    def convertBoardToGraph(self, board: Board):
        adjList = [[] for _ in range(board.n ** 2)]
        for row in range(board.n):
            for col in range(board.n):
                idxAdjList = self.convertRowAndColInGraphIdx(row,col, board.n)
                hrzAdjPieces = board.adjacent_horizontal_values(row, col)
                vrtAdjPieces = board.adjacent_vertical_values(row, col)
                if(hrzAdjPieces[0] != "" and self.canConnectLeftRight(hrzAdjPieces[0], board.grade[row][col])):   
                    adjList[idxAdjList].append(self.convertRowAndColInGraphIdx(row, col - 1, board.n)) 
                
                if(hrzAdjPieces[1] != "" and self.canConnectLeftRight(board.grade[row][col], hrzAdjPieces[1])):
                    adjList[idxAdjList].append(self.convertRowAndColInGraphIdx(row, col + 1, board.n))      
                                
                if(vrtAdjPieces[0] != "" and self.canConnectTopBottom(vrtAdjPieces[0], board.grade[row][col])):   
                    adjList[idxAdjList].append(self.convertRowAndColInGraphIdx(row - 1, col, board.n)) 

                if(vrtAdjPieces[1] != "" and self.canConnectTopBottom( board.grade[row][col], vrtAdjPieces[1])):   
                    adjList[idxAdjList].append(self.convertRowAndColInGraphIdx(row + 1, col, board.n)) 
        
        return adjList

    def dfs(self, adjList, size):
        WHITE = 0
        GREY = 1
        BLACK = 2
        colors = []
        for i in range(size):
            colors.append(WHITE)

        return self.dfs_visit(adjList, 0, colors)
        
    def dfs_visit(self, adj_list, node, colors):
        WHITE = 0
        GREY = 1
        BLACK = 2

        colors[node] = GREY

        for adj in adj_list[node]:
            if colors[adj] == WHITE:
                self.dfs_visit(adj_list, adj, colors)
        
        colors[node] = BLACK

        return colors
        
    """
    Função que verifica se existe alguma peça presente no tabuleiro, tem uma ligação para fora do tabuleiro
    """    
    def verifyNotConectedFronteer(self, board: Board) -> bool:
        for i in range(board.n):
            if self.hasLeftConnection(board.grade[i][0]):
                return False
            if self.hasRightConnection(board.grade[i][board.n-1]):
                return False
            if self.hasTopConnection(board.grade[0][i]):
                return False
            if self.hasBottomConnection(board.grade[board.n-1][i]):
                return False
        return True
                
    def goal_test(self, state: PipeManiaState) -> bool: 
        if state.totPossibleConnections != state.totalConnections:
            return False
        board = state.board
        WHITE = 0
        adjList = self.convertBoardToGraph(board)
        colors = self.dfs(adjList, board.n ** 2)
        for color in colors:
            if color == WHITE:
                return False
        return self.verifyNotConectedFronteer(board)


    def h (self, node: Node):
        return node.state.totPossibleConnections - node.state.totalConnections

    def cannotConnectTop(self, board: Board, row:int, col: int) -> bool:
        if row == 0:
            return True
        if len(board.grade[row - 1][col]) == 3 and not(self.hasBottomConnection(board.grade[row - 1][col])):
            return True
        return False

    def cannotConnectBottom(self, board: Board, row:int, col: int) -> bool:
        if row == board.n - 1:
            return True
        if len(board.grade[row + 1][col]) == 3 and not(self.hasTopConnection(board.grade[row + 1][col])):
            return True
        return False

    def cannotConnectLeft(self, board: Board, row:int, col: int) -> bool:
        if col == 0:
            return True
        if len(board.grade[row][col - 1]) == 3 and not(self.hasRightConnection((board.grade[row][col - 1]))):
            return True
        return False

    def cannotConnectRight(self, board: Board, row:int, col: int) -> bool:
        if col == board.n - 1:
            return True
        if len(board.grade[row][col + 1]) == 3 and not(self.hasLeftConnection(board.grade[row][col + 1])):
            return True
        return False

    def hasTopPieceF(self, board: Board, row:int, col: int) -> bool:
        return row != 0 and board.grade[row - 1][col][0] == 'F'

    def hasBottomPieceF(self, board: Board, row:int, col: int) -> bool:
        return row != board.n - 1 and board.grade[row + 1][col][0] == 'F'

    def hasLeftPieceF(self, board: Board, row:int, col: int) -> bool:
        return col != 0 and board.grade[row][col - 1][0] == 'F'

    def hasRightPieceF(self, board: Board, row:int, col: int) -> bool:
        return col != board.n - 1 and board.grade[row][col + 1][0] == 'F'

    def hasToConnectTop(self, board: Board, row:int, col: int) -> bool:
        return row != 0 and len(board.grade[row - 1][col]) == 3 and self.hasBottomConnection(board.grade[row - 1][col])

    def hasToConnectBottom(self, board: Board, row:int, col: int) -> bool:
        return row != board.n - 1 and len(board.grade[row + 1][col]) == 3 and self.hasTopConnection(board.grade[row + 1][col])

    def hasToConnectLeft(self, board: Board, row:int, col: int) -> bool:
        return col != 0 and len(board.grade[row][col - 1]) == 3 and self.hasRightConnection(board.grade[row][col - 1])

    def hasToConnectRight(self, board: Board, row:int, col: int) -> bool:
        return col != board.n - 1 and len(board.grade[row][col + 1]) == 3 and self.hasLeftConnection(board.grade[row][col + 1])


    """
    Returns the resulting piece. If can fix the piece, then returns the correct fixed piece with a 
    F in the end of the string, other wise, returns the same piece (without a F in the end)
    """
    def canFixPiece(self, board:Board, row, col) -> str:
        cannotConnectTop = self.cannotConnectTop(board, row, col)
        cannotConnectBottom = self.cannotConnectBottom(board, row, col)
        cannotConnectLeft = self.cannotConnectLeft(board, row, col)
        cannotConnectRight = self.cannotConnectRight(board, row, col)

        hasTopPieceF = self.hasTopPieceF(board, row, col)
        hasBottomPieceF = self.hasBottomPieceF(board, row, col)
        hasLeftPieceF = self.hasLeftPieceF(board, row, col)
        hasRightPieceF = self.hasRightPieceF(board, row, col)

        hasToConnectTop = self.hasToConnectTop(board, row, col)
        hasToConnectBottom = self.hasToConnectBottom(board, row, col)
        hasToConnectLeft = self.hasToConnectLeft(board, row, col)
        hasToConnectRight = self.hasToConnectRight(board, row, col)

        if board.grade[row][col][0] == 'V':
            if (cannotConnectTop and cannotConnectRight) or (cannotConnectRight and hasTopPieceF and 
            hasLeftPieceF) or (cannotConnectTop and hasBottomPieceF and hasRightPieceF) or (hasToConnectBottom and 
            hasToConnectLeft) or (hasToConnectLeft and cannotConnectTop) or (hasToConnectBottom and cannotConnectRight) or (hasToConnectLeft
            and hasLeftPieceF and hasTopPieceF) or (hasToConnectBottom and hasBottomPieceF and hasRightPieceF):
                return 'VEF'
            if (cannotConnectBottom and cannotConnectRight) or (cannotConnectRight and hasBottomPieceF and 
            hasLeftPieceF) or (cannotConnectBottom and hasTopPieceF and hasRightPieceF) or (hasToConnectTop and 
            hasToConnectLeft) or (hasToConnectTop and cannotConnectRight) or (hasToConnectLeft and cannotConnectBottom) or (hasToConnectLeft
            and hasLeftPieceF and hasBottomPieceF) or (hasToConnectTop and hasTopPieceF and hasRightPieceF):
                return 'VCF'
            if (cannotConnectLeft and cannotConnectTop) or (cannotConnectTop and hasBottomPieceF and 
            hasLeftPieceF) or (cannotConnectLeft and hasTopPieceF and hasRightPieceF) or (hasToConnectBottom and 
            hasToConnectRight) or (hasToConnectRight and cannotConnectTop) or (hasToConnectBottom and cannotConnectLeft) or (hasToConnectRight
            and hasRightPieceF and hasLeftPieceF) or (hasToConnectBottom and hasBottomPieceF and hasLeftPieceF):
                return 'VBF'
            if (cannotConnectBottom and cannotConnectLeft) or (cannotConnectBottom and hasTopPieceF and 
            hasLeftPieceF) or (cannotConnectLeft and hasBottomPieceF and hasRightPieceF) or (hasToConnectTop and 
            hasToConnectRight) or (hasToConnectRight and cannotConnectBottom) or (hasToConnectTop and cannotConnectLeft) or (hasToConnectRight
            and hasRightPieceF and hasBottomPieceF) or (hasToConnectTop and hasTopPieceF and hasLeftPieceF):
                return 'VDF'
            return board.grade[row][col]
        if board.grade[row][col][0] == 'L':
            if cannotConnectTop or cannotConnectBottom or (hasBottomPieceF and hasTopPieceF) or hasToConnectLeft or hasToConnectRight:
                return 'LHF'
            if cannotConnectLeft or cannotConnectRight or (hasRightPieceF and hasLeftPieceF) or hasToConnectBottom or hasToConnectTop:
                return 'LVF'
            return board.grade[row][col]
        if board.grade[row][col][0] == 'F':
            if ((cannotConnectLeft or hasLeftPieceF) and (cannotConnectTop or hasTopPieceF) and (cannotConnectRight or hasRightPieceF)) or hasToConnectBottom:
                return 'FBF'
            if ((cannotConnectBottom or hasBottomPieceF) and (cannotConnectTop or hasTopPieceF) and (cannotConnectRight or hasRightPieceF)) or hasToConnectLeft:
                return 'FEF'
            if ((cannotConnectBottom or hasBottomPieceF) and (cannotConnectLeft or hasLeftPieceF) and (cannotConnectRight or hasRightPieceF)) or hasToConnectTop:
                return 'FCF'
            if ((cannotConnectBottom or hasBottomPieceF) and (cannotConnectLeft or hasLeftPieceF) and (cannotConnectTop or hasTopPieceF)) or hasToConnectRight:
                return 'FDF'
            return board.grade[row][col]
        if board.grade[row][col][0] == 'B':
            if cannotConnectLeft or (hasToConnectTop and hasToConnectRight and hasToConnectBottom):
                return 'BDF'
            if cannotConnectRight or (hasToConnectBottom and hasToConnectLeft and hasToConnectTop):
                return 'BEF'
            if cannotConnectTop or (hasToConnectLeft and hasToConnectBottom and hasToConnectRight):
                return 'BBF'
            if cannotConnectBottom or (hasToConnectLeft and hasToConnectTop and hasToConnectRight):
                return 'BCF'
        return board.grade[row][col]



    def totPossibleConnectionsPiece(self, piece:str) -> int:
            if piece[0] == 'V' or piece[0] == 'L':
                return 2
            if piece[0] == 'F':
                return 1
            return 3

    def totalConnectionsPiece(self, board:Board, row: int, col: int) -> int:
        piece =  board.grade[row][col] 
        result = 0
        (topPiece, bottomPiece) = board.adjacent_vertical_values(row, col)
        (leftPiece, rightPiece) = board.adjacent_horizontal_values(row, col)
        if topPiece != "" and self.canConnectTopBottom(topPiece, piece):
            result += 1
        if bottomPiece != "" and self.canConnectTopBottom(piece, bottomPiece):
            result += 1
        if leftPiece != "" and self.canConnectLeftRight(leftPiece, piece):
            result += 1
        if rightPiece != "" and self.canConnectLeftRight(piece, rightPiece):
            result += 1
        
        return result
            


        
    def totPossibleConnectionsBoard(self, board) -> int:
        totPossConnect = 0
        for row in range(board.n):
            for col in range(board.n):
                totPossConnect += self.totPossibleConnectionsPiece(board.grade[row][col])
        return totPossConnect

    def totalConnectionsBoard(self, board) -> int:
        totalConnections = 0
        for row in range(board.n):
            for col in range(board.n):
                totalConnections += self.totalConnectionsPiece(board, row, col)
        return totalConnections
    

    def fixPieces(self):
        #Percorrer todas as peças (usar board do estado inicial)
        #ver para cada uma se pode fixar - chamar função - meter igual a valor da função nesse sitio
        #Se puder adicionar à lista os indices dos adjacentes que ainda não estão fixos- retorna com length 3
        #Chamar função para fixar peças adjacentes que recebe a lista
        #Ver se está a alterar no board e no board do estado inicial - é suposto estar a alterar nos dois
        #Se não tiver por para alterar
        board = self.initial.board
        adjacentList = []
        for i in range(board.n):
            for j in range(board.n):
                board.grade[i][j] = self.canFixPiece(board, i, j)
                if len(board.grade[i][j]) == 3:
                    while [i,j] in adjacentList:
                        adjacentList.remove([i, j])
                    adjVer = board.adjacent_vertical_values(i, j)
                    adjHor = board.adjacent_horizontal_values(i, j)
                    if len(adjVer[0]) != 3 and len(adjVer[0]) != 0:
                        adjacentList.append([i - 1, j])
                    if len(adjVer[1]) != 3 and len(adjVer[1]) != 0:
                        adjacentList.append([i + 1, j])
                    if len(adjHor[0]) != 3 and len(adjHor[0]) != 0:
                        adjacentList.append([i, j - 1]) 
                    if len(adjHor[1]) != 3 and len(adjHor[1]) != 0:
                        adjacentList.append([i, j + 1])
        if len(adjacentList) != 0:
            self.fixAdjacentPieces(adjacentList)

        self.initial.totPossibleConnections = self.totPossibleConnectionsBoard(self.initial.board)
        self.initial.totalConnections = self.totalConnectionsBoard(self.initial.board)
        return
                

    def fixAdjacentPieces(self, listIndexes: []) -> []:
        #TO DO
        #Guardar uma matriz n-n em que para cada entrada guardamos true se ja verificamos se essa
        # esse peça pode ser fixada neste ciclo - começa a false
        # Para cada indice da lista, verifica na matriz se ainda nao vimos e depois vemos se podemos fixar,
        # se pudermos altera valor e acrescenta os indices dos seus adjacentes à lista se nao esta fixa ainda
        # se a lista de input não for vazia chama a função outra vez para  lista, se não dá return vazio
        #Desta forma fica em loop até fixar tudo o que der

        #Depois é só atualizar resto do codigo para dar para peças de tamanho 3
        adjacentList = []
        board = self.initial.board
        verifiedPiecesMtrx = [[False for _ in range(board.n)] for _ in range(board.n)]
        for idx in listIndexes:
            row = idx[0]
            col = idx[1]
            if verifiedPiecesMtrx[row][col] == True:
                continue
            board.grade[row][col] = self.canFixPiece(board, row, col)
            if len(board.grade[row][col]) == 3:
                    while [row,col] in adjacentList:
                        adjacentList.remove([row, col])
                    adjVer = board.adjacent_vertical_values(row, col)
                    adjHor = board.adjacent_horizontal_values(row, col)
                    if len(adjVer[0]) != 3 and len(adjVer[0]) != 0:
                        adjacentList.append([row - 1, col])
                    if len(adjVer[1]) != 3 and len(adjVer[1]) != 0:
                        adjacentList.append([row + 1, col])
                    if len(adjHor[0]) != 3 and len(adjHor[0]) != 0:
                        adjacentList.append([row, col - 1]) 
                    if len(adjHor[1]) != 3 and len(adjHor[1]) != 0:
                        adjacentList.append([row, col + 1])
            verifiedPiecesMtrx[row][col] = True
        if len(adjacentList) != 0:
            self.fixAdjacentPieces(adjacentList)

        return


    """
    Returns the list of the actions that are possible for a piece, in a row and a col. 
    """
    def allOptionsPiece(self, board, row, col) -> [str]:
        cannotConnectTop = self.cannotConnectTop(board, row, col)
        cannotConnectBottom = self.cannotConnectBottom(board, row, col)
        cannotConnectLeft = self.cannotConnectLeft(board, row, col)
        cannotConnectRight = self.cannotConnectRight(board, row, col)

        hasTopPieceF = self.hasTopPieceF(board, row, col)
        hasBottomPieceF = self.hasBottomPieceF(board, row, col)
        hasLeftPieceF = self.hasLeftPieceF(board, row, col)
        hasRightPieceF = self.hasRightPieceF(board, row, col)

        hasToConnectTop = self.hasToConnectTop(board, row, col)
        hasToConnectBottom = self.hasToConnectBottom(board, row, col)
        hasToConnectLeft = self.hasToConnectLeft(board, row, col)
        hasToConnectRight = self.hasToConnectRight(board, row, col)

        allOptions = []
        
        if board.grade[row][col][0] == 'V':
            if not(hasToConnectRight or hasToConnectBottom or cannotConnectLeft or cannotConnectTop or (hasLeftPieceF and hasTopPieceF)):
                allOptions.append((row, col, 'VCF'))
            if not(hasToConnectTop or hasToConnectLeft or cannotConnectBottom or cannotConnectRight or (hasBottomPieceF and hasRightPieceF)):
                allOptions.append((row, col, 'VBF'))
            if not(hasToConnectRight or hasToConnectTop or cannotConnectLeft or cannotConnectBottom or (hasLeftPieceF and hasBottomPieceF)):
                allOptions.append((row, col, 'VEF'))
            if not(hasToConnectLeft or hasToConnectBottom or cannotConnectRight or cannotConnectTop or (hasRightPieceF and hasTopPieceF)):
                allOptions.append((row, col, 'VDF'))

        if board.grade[row][col][0] == 'B':
            if not(hasToConnectBottom or cannotConnectRight or cannotConnectTop or cannotConnectLeft or (hasRightPieceF and hasTopPieceF and hasLeftPieceF)):
                allOptions.append((row, col, 'BCF'))
            if not(hasToConnectTop or cannotConnectRight or cannotConnectBottom or cannotConnectLeft or (hasRightPieceF and hasBottomPieceF and hasLeftPieceF)):
                allOptions.append((row, col, 'BBF'))
            if not(hasToConnectRight or cannotConnectTop or cannotConnectLeft or cannotConnectBottom or (hasTopPieceF and hasLeftPieceF and hasBottomPieceF)):
                allOptions.append((row, col, 'BEF'))
            if not(hasToConnectLeft or cannotConnectRight or cannotConnectTop or cannotConnectBottom or (hasRightPieceF and hasTopPieceF and hasBottomPieceF)):
                allOptions.append((row, col, 'BDF'))

        if board.grade[row][col][0] == 'L':
            if not(hasToConnectBottom or hasToConnectTop or cannotConnectLeft or cannotConnectRight or (hasRightPieceF and hasLeftPieceF)):
                allOptions.append((row, col,'LHF'))
            if not(hasToConnectLeft or hasToConnectRight or cannotConnectBottom or cannotConnectTop or (hasBottomPieceF and hasTopPieceF)):
                allOptions.append((row, col, 'LVF'))
            
        if board.grade[row][col][0] == 'F':
            if not(hasToConnectLeft or hasToConnectRight or hasToConnectBottom or cannotConnectTop or hasTopPieceF):
                allOptions.append((row, col, 'FCF'))
            if not(hasToConnectLeft or hasToConnectRight or hasToConnectTop or cannotConnectBottom or hasBottomPieceF):
                allOptions.append((row, col, 'FBF'))
            if not(hasToConnectTop or hasToConnectRight or hasToConnectBottom or cannotConnectLeft or hasLeftPieceF):
                allOptions.append((row, col, 'FEF'))
            if not(hasToConnectLeft or hasToConnectTop or hasToConnectBottom or cannotConnectRight or hasRightPieceF):
                allOptions.append((row, col, 'FDF'))

        return allOptions



if __name__ == "__main__":
    # TODO:
    # Ler o ficheiro do standard input,
    # Usar uma técnica de procura para resolver a instância,
    # Retirar a solução a partir do nó resultante,
    # Imprimir para o standard output no formato indicado.

    # Ler grelha do figura 1a:
    # Ler grelha do figura 1a:
    board = Board.parse_instance()
    # Criar uma instância de PipeMania:
    problem = PipeMania(board)
    problem.fixPieces()
    # Obter o nó solução usando a procura em profundidade:
    goal_node = depth_first_tree_search(problem)
    #Verificar se foi atingida a solução
    if goal_node != None:
        goal_node.state.board.print()
    else:
        print("Failure")