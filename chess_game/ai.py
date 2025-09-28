from .board import *
from .pieces import *
from .game import *
import random


class CPU: 
    def __init__(self):
        self.board = Board()
        self.game = Game()


    def AImove(self,board,game):
        AImoves = []
        turncolour = game.Get_Turn()
        for i in range(0,8):
            for j in range(0,8):
                if board.board[i][j] != 0: 
                    board.board[i][j].update_all_moves(board)     
                    board.board[i][j].update_temp_moves(board)  

        for i in range(8):
            for j in range(8):
                if board.board[i][j] != 0:
                    holdingvalue = board.board[i][j].movestostopcheck(board,turncolour,game)
                    AImoves.append(holdingvalue)

        #print(len(AImoves))
        
        #print(AImoves)

         


