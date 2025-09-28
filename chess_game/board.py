import pygame
from .constants import *
from .pieces import Rook
from .pieces import Pawn
from .pieces import Queen
from .pieces import Bishop
from .pieces import King
from .pieces import Knight
from .game import *



turn = 2

tempstate = [["BR","BN","BB","BQ","BK","BB","BN","BR"],
                ["BP","BP","BP","BP","BP","BP","BP","BP"],
                ["0","0","0","0","0","0","0","0"],
                ["0","0","0","0","0","0","0","0"],
                ["0","0","0","0","0","0","0","0"],
                ["0","0","0","0","0","0","0","0"],
                ["WP","WP","WP","WP","WP","WP","WP","WP"],
                ["WR","WN","WB","WK","WQ","WB","WN","WR"]]




class Board:
    def __init__(self):
        #creates a 2D array 8 rows and 8 columns 
        self.board = [[0 for x in range(8)] for _ in range(8)]
        #adds each indavidiual piece
        self.board[0][0] = Rook(0, 0, "black", "Rook")
        self.board[0][1] = Knight(0, 1, "black", "Knight")
        self.board[0][2] = Bishop(0, 2, "black", "Bishop")
        self.board[0][3] = Queen(0, 3, "black", "Queen")
        self.board[0][4] = King(0, 4, "black", "King")
        self.board[0][5] = Bishop(0, 5, "black", "Bishop")
        self.board[0][6] = Knight(0, 6, "black", "Knight")
        self.board[0][7] = Rook(0, 7, "black", "Rook")

        self.board[1][0] = Pawn(1, 0, "black", "Pawn")
        self.board[1][1] = Pawn(1, 1, "black", "Pawn")
        self.board[1][2] = Pawn(1, 2, "black", "Pawn")
        self.board[1][3] = Pawn(1, 3, "black", "Pawn")
        self.board[1][4] = Pawn(1, 4, "black", "Pawn")
        self.board[1][5] = Pawn(1, 5, "black", "Pawn")
        self.board[1][6] = Pawn(1, 6, "black", "Pawn")
        self.board[1][7] = Pawn(1, 7, "black", "Pawn")

        self.board[7][0] = Rook(7, 0, "white", "Rook")
        self.board[7][1] = Knight(7, 1, "white", "Knight")
        self.board[7][2] = Bishop(7, 2, "white", "Bishop")
        self.board[7][4] = King(7, 4, "white", "King")
        self.board[7][3] = Queen(7, 3, "white", "Queen")
        self.board[7][5] = Bishop(7, 5, "white", "Bishop")
        self.board[7][6] = Knight(7, 6, "white", "Knight")
        self.board[7][7] = Rook(7, 7, "white", "Rook")

        self.board[6][0] = Pawn(6, 0, "white", "Pawn")
        self.board[6][1] = Pawn(6, 1, "white", "Pawn")
        self.board[6][2] = Pawn(6, 2, "white", "Pawn")
        self.board[6][3] = Pawn(6, 3, "white", "Pawn")
        self.board[6][4] = Pawn(6, 4, "white", "Pawn")
        self.board[6][5] = Pawn(6, 5, "white", "Pawn")
        self.board[6][6] = Pawn(6, 6, "white", "Pawn")
        self.board[6][7] = Pawn(6, 7, "white", "Pawn")



    def draw_squares(self, WIN):
        #fills the screen light brown
        WIN.fill(LIGHT_BROWN)
        for row in range(ROWS):
            #starts at the 
            for column in range(row % 2, ROWS, 2):
                pygame.draw.rect(WIN, CREAM, (row * SS, column * SS, SS, SS))

    def draw_pieces(self, WIN):
        for row in range(ROWS):
             for col in range(COLS):
                #checks if the value in the array is empty as this does not need displaying
                if self.board[row][col] == 0:
                    continue
                else:   
                    #piece variable is created with the fuse of the colour and type which match the constants
                    # in constants.py
                    piece = eval(self.board[row][col].colour + self.board[row][col].type)
                    WIN.blit(piece,(col*SS,row*SS))
                    

    def draw(self, win):
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    self.board[i][j].draw_selected_piece(win)



    def select(self,x,y,board,game):
        #gets current turn colour.
        turncolour = game.Get_Turn()
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    #calls the piece method update_temp_moves and update_all _moves
                    self.board[i][j].update_temp_moves(board)
                    self.board[i][j].update_all_moves(board)

        #find if the piece is currently checked to change the vale later in the algorithm 
        currently_checked = self.isincheck()
        
        #refines the valid moves of each piece.
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    #sets the move list to the move list returned by safe_moves
                    self.board[i][j].store = self.board[i][j].safe_moves(board,turncolour,game)
                    
        #calls the reset moves to reset the self.moves attrubute of each piece to []
        self.reset_moves()
        for i in range(8):
            for j in range(8):
                #adds the moves sotred in the store attrite to the move attribute
                if self.board[i][j] != 0 and self.board[i][j].colour == turncolour:
                    self.board[i][j].moves = self.board[i][j].store 
                    
       
        for i in range(8):
                for j in range(8):
                    if self.board[i][j] != 0:
                        #locates a selected piece and makes sure it has valid moves
                        if self.board[i][j].selected == True and self.board[i][j].moves != None:
                            #if the selected piece is not equal to the current turn colour exit the loop.
                            if self.board[i][j].colour != turncolour :
                                break
                
                            #itterates through the valid moves of the selected piece 
                            for k in range(0,len(self.board[i][j].moves)):
                                #checks to see if the mouse square has clicked on a valid move. 
                                if self.board[i][j].moves[k][0]  == x and self.board[i][j].moves[k][1] ==y:

                                    #calls the piece move method to move the piece to x,y
                                    self.board[i][j].pmove(x,y,board,game)

                                    #if the value of currently_checked is true
                                    if currently_checked == True:
                                        #call the uncheck method
                                        self.uncheck()


                                    #find if a move caused check using the move_caused_check method 
                                    checked = self.move_caused_check(board,game,turncolour)
                                    # if the value in the first index of the tuple returned form the function is True then
                                    if checked[0] == True:
                                        #makes the king pieces checked attribute True 
                                        self.board[checked[1]][checked[2]].checked = True

                                    #updates the turn colour
                                    game.Update_Turn()   
                                    turncolour = game.Get_Turn()                 
                                    self.checkmate(turncolour,game,board)               
                                    break
  
                    else:
                        continue 

        #gets the new value of turn colour
        turncolour = game.Get_Turn()
     
        #changes all pieces selected attribute to Flase
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    self.board[i][j].selected = False
                    
        #if there is a piece object where the mouse was clicked change its selected attribute to True 
        if self.board[x][y] != 0:
            if self.board[x][y].colour == turncolour:
                self.board[x][y].selected = True
        


    def Dmoves(self,turncolour,board):
        templist = []
        
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    self.board[i][j].update_all_moves(board)
                    if self.board[i][j].colour == turncolour:
                        if self.board[i][j].moves != None:
                            for k in range(0,len(self.board[i][j].moves)):
                                templist.append(self.board[i][j].moves[k])
        
        seen = set()
        LOSmoves = []
        for item in templist:
            tup = tuple(item)
            if tup not in seen:
                LOSmoves.append(item)
                seen.add(tup)
        
        #print("************LOS MOVES ************ ")
        #print(LOSmoves)

        return(LOSmoves)

    def reset_moves(self):
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    #sets each pieces moves attribute back to []
                    self.board[i][j].moves = [] 
                 
    def deselect(self):
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0:
                    self.board[i][j].selected = False

    def uncheck(self):
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0 :
                    #if the king is checked it makes it false
                    if self.board[i][j].checked == True:
                        self.board[i][j].checked = False
                    
    def isincheck(self):
        for i in range(8):
            for j in range(8):
                #checks for int values as they have not attribute of checked
                if self.board[i][j] != 0:
                    if self.board[i][j].checked == True:
                        return True 
        return False
   
    def checkmate(self,turncolour,game,board):
        #find if the king is currenlty in check.
        check = self.isincheck()
        moves_avaliable = False
        #itterates through the board array
        for i in range(8):
            for j in range(8):
                if self.board[i][j] != 0 and self.board[i][j].colour == turncolour:
                    #finds all the legal moves avaliable 
                    holdingvalue = self.board[i][j].safe_moves(board,turncolour,game)
                    #if there is any valid moves the lenth of the array will be 1 or more.
                    #this indicates no Checkamte or stalmate
                    if len(holdingvalue) >= 1 :
                        moves_avaliable = True
                        break
        #checks if there are no moves avalialbe 
        if moves_avaliable == False: 
            #is the king also in check
            if check == True: 
                print("checkmate")
                #updates the checkmate attribute of the game class to True
                game.Checkmate = True 
            #is the king not in check
            if check == None:
                print("stalemate")
                #upadtes the stalemate attribute of game to true 
                game.Stalemate = True 
        
                                    
    def move_caused_check(self,board,game,turncolour):
        #LOSmoves ( line of sight moves) is defined from the boards calss Dmoves method
        LOSmoves = self.Dmoves(turncolour,board) 
        for i in range(0,8):
            for j in range(0,8):
                if self.board[i][j] != 0:
                    #locates the opposite colours king piece. 
                    if self.board[i][j].type == "King" and self.board[i][j].colour != turncolour:
                        #itterates through the LOSmoves list
                        for k in range(0,len(LOSmoves)):
                            #if the coordinates of the king match the coordinates of the los moves then the
                            if LOSmoves[k][0] == i and LOSmoves[k][1] == j :
                                #returns a tuple with true and the kings position
                                temp = (True,i,j)
                                return temp
                                break
                        #if the king is safe retuns a tuple with false and the kings position. 
                        temp = (False,i,j)
                        return temp
                            


 


