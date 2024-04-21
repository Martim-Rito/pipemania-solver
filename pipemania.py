from classes import Board
#from classes import PipeManiaState

board = Board.parse_instance()
board.print_grade()


"""grade = [['FB', 'FA', 'FC'],
    ['DB', 'DA', 'DC'],
    ['AB', 'CD', 'TM']]
board = Board(grade, 3)
board.print_grade()
print(board.adjacent_horizontal_values(0, 0))
print(board.adjacent_horizontal_values(1, 1))
print(board.adjacent_horizontal_values(2,2))
print(board.adjacent_vertical_values(0, 0))
print(board.adjacent_vertical_values(1, 1))
print(board.adjacent_vertical_values(2, 2))"""