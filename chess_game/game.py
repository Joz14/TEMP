from .board import *
from .pieces import *
from .pieces import Rook
from .pieces import Pawn
from .pieces import Queen
from .pieces import Bishop
from .pieces import King
from .pieces import Knight
class Game:
    def __init__ (self):
        self.Turn = "white"
        #print("should not be here")
        self.Made_Moves = []
        self.Stalemate = False
        self.Checkmate = False
        self.undo = []
        self.player1 = ""
        self.player2 = ""
        self.user_name = ""
        self.white_move_count = 0 
        self.black_move_count = 0 
    def Update_Turn(self):
        if self.Turn == "white":
            self.Turn = "black"
            self.white_move_count += 1
 
        elif self.Turn == "black":
            self.Turn = "white"
            self.black_move_count += 1
 
    def Get_Turn(self):
        return self.Turn

    def get_opposite_turn(self):
        if self.Turn == "white":
            return "black"
        else:
            return "white"

    def undomove(self,board):
        #checks their is moves to undo
        if len(self.undo) != 0:
            #pops the most resent move off the list 
            recent = self.undo.pop()
            #handels the revival of pieces if there is a piece object detected 
            if recent[2] != 0:
                #finds the type of piece so the class init funciton can be called 
                key = recent[2].type
                board.board[recent[0][0]][recent[0][1]] = board.board[recent[1][0]][recent[1][1]]
                board.board[recent[1][0]][recent[1][1]] = eval(key+"(recent[1][0],recent[1][1],recent[2].colour,recent[2].type)")
            #moves the piece back using the coordinates from the recent move 
            else:
                board.board[recent[0][0]][recent[0][1]] = board.board[recent[1][0]][recent[1][1]]
                board.board[recent[1][0]][recent[1][1]] = 0

            board.board[recent[0][0]][recent[0][1]].row = recent[0][0]
            board.board[recent[0][0]][recent[0][1]].column = recent[0][1]
            
            turncolour = self.Get_Turn()
            if turncolour == "black":
                self.white_move_count -= 1
                self.black_move_count -= 1
            else:
                self.black_move_count -= 1
                self.white_move_count -= 1

            check = board.isincheck()
            if check == True:
                board.uncheck()
            
            self.Update_Turn()
            
            for i in range(8):
                for j in range(8):
                    if board.board[i][j] != 0:
                        board.board[i][j].update_all_moves(board)
                        #uses the move_caused_check method to find if the king is in check
                        checked = board.move_caused_check(board,self,turncolour)
                        #if the king is in check
                        if checked == True:
                            #finds the king piece and changes its checked attribute
                            if board.board[i][j].type == "King" and board.board[i][j].colour != turncolour:
                                board.board[i][j].checked = True 
            
            

