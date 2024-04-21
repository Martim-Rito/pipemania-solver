class Board:
  """ Representação interna de uma grelha de PipeMania. """
  def __init__ (self, grade, n):
      self.grade = grade
      self.n = n

  
  def adjacent_vertical_values(self, row: int, col: int) -> (str, str):
    """ Devolve os valores imediatamente acima e abaixo,
    respectivamente. Devolve string vazia se for fora do quadro"""
    if row <= 0 or row > self.n: 
        aboveValue =  ""
    else:
        aboveValue = self.grade[row - 1][col]
    if row < -1 or row >= self.n - 1:
        belowValue = ""
    else: 
        belowValue = self.grade[row + 1][col]
    return [aboveValue, belowValue]

  def adjacent_horizontal_values(self, row: int, col: int) -> (str, str):
    """ Devolve os valores imediatamente à esquerda e à direita,
      respectivamente. Devolve string vazia se for fora do quadro"""
    if col <= 0 or col > self.n:
        leftValue = ""
    else:
        leftValue = self.grade[row][col - 1]
    
    if col <= -2 or col >= self.n - 1:
      rightValue = ""
    else :
      rightValue = self.grade[row][col + 1]
    return [leftValue, rightValue]
  
  def print_grade(self):
    for i in range(self.n):
      for j in range(self.n):
        if j != self.n - 1:
          print(self.grade[i][j], end='\t')
        else: 
          print(self.grade[i][j])

        
  @staticmethod
  def parse_instance():
    grade = []
    while True:
        try:
            text = input()
            line = text.strip().split("  ")  # Divide a linha em pares de letras
            if not line:  # Se a linha estiver vazia, encerra o loop
                break
            
            grade.append(line)  # Adiciona a linha à grade
            
        except EOFError:  # Se alcançar o final do arquivo de entrada, encerra o loop
            break
    board = Board(grade, len(grade))
    return board 


# TODO: outros metodos da classe


#class PipeMania(Problem):
 # def __init__(self, initial_state: Board, goal_state: Board):
    """ O construtor especifica o estado inicial. """
    # TODO
   # pass
  #def actions(self, state: State):
    """ Retorna uma lista de ações que podem ser executadas a
    partir do estado passado como argumento. """
    # TODO
  #  pass
  #def result(self, state: State, action):
    """ Retorna o estado resultante de executar a 'action' sobre
    'state' passado como argumento. A ação a executar deve ser uma
    das presentes na lista obtida pela execução de
    self.actions(state). """
    # TODO
   # pass
  #def h(self, node: Node):
    """ Função heuristica utilizada para a procura A*. """
    # TODO
  #  pass

#class PipeManiaState:
  #state_id = 0
  #def __init__(self, board):
    #self.board = board
    #self.id = PipeManiaState.state_id
    #PipeManiaState.state_id += 1
  #def __lt__(self, other):
    """ Este método é utilizado em caso de empate na gestão da lista
    de abertos nas procuras informadas. """
    #return self.id < other.id
