import pygame 
from .board import * 
from .constants import *



class Piece:
    def __init__(self,row,column,colour,type):
        self.row = row 
        self.column = column
        self.colour = colour
        self.type = type #each piece type will be stored here
        self.moves = [] #each pieces valid moves will be stored in this attribute
        self.selected = False #bool of weather a piece is selected 
        self.checked = False #bool of weather a king piece is in check
        self.tempmoves = []
        self.store = []
        
  
    def pmove(self,x,y,Board,game):
        game.undo.append([[self.row,self.column],[x,y],Board.board[x][y]])
        Board.board[x][y] = Board.board[self.row][self.column]
        Board.board[self.row][self.column] = 0
        self.row,self.column = x,y
      
    def isselected(self):
        return self.selected

    def safe_moves(self,board,turncolour,game):
        #checks if the piece the piece has some temp moves avaliable and that the colour of the go matches  the piece
        if self.tempmoves != None and self.colour == turncolour:
            Uncheckmoves = [] 
            #itterates through the pieces temp moves list 
            for k in range(0, len(self.tempmoves)):
                #sets the prievew move to one of the moves in the tempmoves list.
                PreviewMove = self.tempmoves[k]
                #as pieces may be taken the current value in the square the piece is moving to is stored. 
                #this allows for revival of the piece later on 
                storage = board.board[PreviewMove[0]][PreviewMove[1]]
                #temperarily moves the piece to one of its valid moves
                board.board[PreviewMove[0]][PreviewMove[1]] = board.board[self.row][self.column]
                board.board[self.row][self.column]= 0 

                #as the move_caused_check function is desined to check if the oppos king is in check after a move.
                #here we need to check if the current colours king its still in check afte each.
                #uses the get_opposite_turn to achive this.
                colour = game.get_opposite_turn()

                #updates all moves for the new board position
                for i in range(8):
                    for j in range(8):
                        if board.board[i][j] != 0:
                            board.board[i][j].update_all_moves(board)

                #calls the move_caused_check function and find if the king is still in check
                answer = board.move_caused_check(board,game,colour)
                      
                #if the king is still in check the move is invalid. 
                if answer[0] == True:
                    
                    #reswaps the moves back to orignal using the storage 
                    board.board[self.row][self.column] = board.board[PreviewMove[0]][PreviewMove[1]]
                    board.board[PreviewMove[0]][PreviewMove[1]] = storage 
                        
                #if the king is not in check the move is valid. 
                elif answer[0] == False:
                    #reswaps the moves back to orignal using the storage 
                    board.board[self.row][self.column] = board.board[PreviewMove[0]][PreviewMove[1]]
                    board.board[PreviewMove[0]][PreviewMove[1]] = storage
                    Uncheckmoves.append([PreviewMove[0],PreviewMove[1]])

            #returns the list
            return Uncheckmoves
            
      
    def draw_selected_piece(self,win):
        x = (self.column*80) + 4
        y = (self.row*80) + 4
        #print(Avaliable_moves[0][1])
        #print(Avaliable_moves)
        if self.selected == True:
            pygame.draw.rect(win, (LBLUE), (x,y,72,72),3)
            Avaliable_moves = self.moves
            #print(Avaliable_moves)
            #print(Avaliable_moves)
            if Avaliable_moves != None or 0:
                for i in range(0,len(Avaliable_moves)):
                    #print(Avaliable_moves[i])
                    #print(Avaliable_moves[i][0])
                    pygame.draw.circle(win, LBLUE, (((Avaliable_moves[i][1])*80+40),((Avaliable_moves[i][0])*80)+40), 6)

        if self.checked == True:
            pygame.draw.rect(win, (255,0,0), (x+3,y+3,66,66),3)
            
            

            
    def update_all_moves(self,board):
         self.moves = self.Valid_moves(board)        

    def update_temp_moves(self,board):
        self.tempmoves = self.Valid_moves(board)  
            
   
class Pawn(Piece):    
    def Valid_moves(self,Board):
        Vmoves = []
        if self.colour == "white":
            #if the pawn is on its starting square then 
            if self.row == 6:
                #adds a move 2 infornt of the pawn if the sqaure is empty 
                if Board.board[self.row-2][self.column] == 0:
                    Vmoves.append([self.row-2,self.column])

            #if the pawn is on 0 then make the pawns sqaure a Queen Obeject 
            elif self.row == 0:
                Board.board[self.row][self.column] = Queen(self.row, self.column, "white", "Queen")            
            
            #if the sqaure directly inforn of the pawn is clear add a move. 
            if Board.board[self.row-1][self.column] == 0:
                Vmoves.append([self.row-1,self.column])
            #cehcks to see if the pawn can take a piece on either diagonal as long as it stays within the board
            if self.column+1 <= 7:
                if Board.board[self.row-1][self.column+1] != 0:
                    if  Board.board[self.row-1][self.column+1].colour == "black": 
                        Vmoves.append([self.row-1,self.column+1])
            if self.column-1 >= 0:
                if Board.board[self.row-1][self.column-1] != 0:
                    if  Board.board[self.row-1][self.column-1].colour == "black": 
                        Vmoves.append([self.row-1,self.column-1])

        if self.colour == "black":
            if self.row == 1:
                if Board.board[self.row+2][self.column] == 0:
                    Vmoves.append([self.row+2,self.column])
 
            elif self.row == 7:
                Board.board[self.row][self.column] = Queen(self.row, self.column, "white", "Queen")   
            if Board.board[self.row+1][self.column] == 0:
                        # if empty adds a valid move ahead 
                        Vmoves.append([self.row+1,self.column])
            if self.column+1 <= 7:
                #checks to see if the ahead sqaure to the right is empty for a take 
                    if Board.board[self.row+1][self.column+1] != 0:
                        #check its not its own piece 
                        if  Board.board[self.row+1][self.column+1].colour == "white": 
                            Vmoves.append([self.row+1,self.column+1])
            if self.column-1 >= 0:
                #checks to see if the ahead sqaure to the left is empty for a take 
                    if Board.board[self.row+1][self.column-1] != 0:
                        if  Board.board[self.row+1][self.column-1].colour == "white": 
                            Vmoves.append([self.row+1,self.column-1])

        return Vmoves
                    

class King(Piece):
    def Valid_moves(self,board):
        Vmoves = []
        #starts in the top left of the kings current square
        for i in range (0,3):
            #checks that the sqaure is still on the board for the y 
            if (self.row-1+i == 8) or self.row-1+i == -1 : 
                continue
            for j in range(0,3):
                #checks that the square is sitll on the board for x
                if self.column-1+j == 8 or self.column-1+j == -1 :
                    continue
                #if it the sqaure its checking is its current square it moves on as its not a valid move
                if self.row-1+i == self.row and self.column+j-1 == self.column:
                    continue
      
                else:  
                    #conditions to disallow taking its own pieces     
                    if board.board[self.row-1+i][self.column+j-1] != 0:          
                        if board.board[self.row-1+i][self.column+j-1].colour != self.colour:
                            Vmoves.append([self.row-1+i,self.column+j-1])   
                    else:
                        Vmoves.append([self.row-1+i,self.column+j-1])              
        return Vmoves
      

class Queen(Piece):
    def Valid_moves(self,board):
        Vmoves = []
        ###UP 
        for i in range(self.row-1,-1,-1):
            if board.board[i][self.column] != 0:
                if board.board[i][self.column].colour != self.colour:
                     Vmoves.append([i,self.column])
                     break
                else:
                    break
            else:
                Vmoves.append([i,self.column])

        ###DOWN
        for i in range(self.row+1,8):

            if board.board[i][self.column] != 0:
                if board.board[i][self.column].colour != self.colour:
                    Vmoves.append([i,self.column])
                    break
                else:
                    break
            else:
                Vmoves.append([i,self.column])

        ####left
        for i in range(self.column-1,-1,-1):
            if board.board[self.row][i] != 0:
                if board.board[self.row][i].colour != self.colour:
                     Vmoves.append([self.row,i])
                     break
                else:
                    break
            else:
                Vmoves.append([self.row,i])

        ###right
        for i in range(self.column+1,8):
            if board.board[self.row][i] != 0:
                if board.board[self.row][i].colour != self.colour:
                    Vmoves.append([self.row,i])
                    break
                else:
                    break
            else:
                Vmoves.append([self.row,i])        
                
        #top left half moment 
        for i in range(0,self.row) :
            if (0 <= self.column+i+1 <= 7): 
                if (0 <= self.row-i-1 <= 7):
                    if board.board[self.row-i-1][self.column+i+1] != 0:
                        if board.board[self.row-i-1][self.column+i+1].colour != self.colour: 
                            Vmoves.append([self.row-i-1,self.column+i+1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row-i-1,self.column+i+1])
                else: 
                    break
            else:
                 break
                
        #top left half moment 
        for i in range(0,self.row) :
            if (0 <= self.column-i-1 <= 7): 
                if (0 <= self.row-i-1 <= 7): 
                    if board.board[self.row-i-1][self.column-i-1] != 0:
                        if board.board[self.row-i-1][self.column-i-1].colour != self.colour: 
                            Vmoves.append([self.row-i-1,self.column-i-1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row-i-1,self.column-i-1])
                else: 
                    break
            else:
                 break

        #bottom left 
        for i in range(0,8-self.row) :
            if (0 <= self.column-i-1 <= 7): 
                if (0 <= self.row+i+1 <= 7): 
                    if board.board[self.row+i+1][self.column-i-1] != 0:
                        if board.board[self.row+i+1][self.column-i-1].colour != self.colour: 
                            Vmoves.append([self.row+i+1,self.column-i-1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row+i+1,self.column-i-1])
                else: 
                    break
            else:
                 break

        #bottom right 
        for i in range(0,8-self.row) :
            if (0 <= self.column+i+1 <= 7): 
                if (0 <= self.row+i+1 <= 7): 
                    if board.board[self.row+i+1][self.column+i+1] != 0:
                        if board.board[self.row+i+1][self.column+i+1].colour != self.colour: 
                            Vmoves.append([self.row+i+1,self.column+i+1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row+i+1,self.column+i+1])
                else: 
                    break
            else:
                 break
                  
        return Vmoves


class Rook(Piece) :
    def Valid_moves(self,board):
        Vmoves = []
        ###UP move gen
        for i in range(self.row-1,-1,-1):
            if board.board[i][self.column] != 0:
                if board.board[i][self.column].colour != self.colour:
                     Vmoves.append([i,self.column])
                     break
                else:
                    break
            else:
                Vmoves.append([i,self.column])

        ###DOWN move gen
        for i in range(self.row+1,8):
            
            if board.board[i][self.column] != 0:
                if board.board[i][self.column].colour != self.colour:
                    Vmoves.append([i,self.column])
                    break
                else:
                    break
            else:
                Vmoves.append([i,self.column])

        ####left move gen
        for i in range(self.column-1,-1,-1):
            if board.board[self.row][i] != 0:
                if board.board[self.row][i].colour != self.colour:
                     Vmoves.append([self.row,i])
                     break
                else:
                    break
            else:
                Vmoves.append([self.row,i])

        ###right move gen
        for i in range(self.column+1,8):
            #print(i)
            if board.board[self.row][i] != 0:
                if board.board[self.row][i].colour != self.colour:
                    Vmoves.append([self.row,i])
                    break
                else:
                    break
            else:
                Vmoves.append([self.row,i])
        return Vmoves
        
   
class Knight(Piece):
    def Valid_moves(self,board):
        Vmoves = []
        #up 2 left right -+1
        for i in range(0,3,2):
            #validation checks to make sure that the valid moves are on the board
            if (self.row-2 <= -1) or (self.column-1+i <= -1) or (self.column-1+i>= 8):
                continue
            else:
                 #checks to see if a piece is on the way and if that piece can be taken 
                if board.board[self.row-2][self.column-1+i] != 0:
                    if board.board[self.row-2][self.column-1+i].colour != self.colour:
                        Vmoves.append([self.row-2,self.column-1+i])
                else:
                    Vmoves.append([self.row-2,self.column-1+i])

        #down 2 right left +-1 
        for i in range(0,3,2):
            #validation checks to make sure that the valid moves are on the board
            if (self.row+2 >= 8) or (self.column-1+i <= -1) or (self.column-1+i>= 8):
                continue
            else:
                 #checks to see if a piece is on the way and if that piece can be taken 
                if board.board[self.row+2][self.column-1+i] != 0:
                    if board.board[self.row+2][self.column-1+i].colour != self.colour:
                        Vmoves.append([self.row+2,self.column-1+i])
                else:
                    Vmoves.append([self.row+2,self.column-1+i])
        
        #left 2 up dwon +- 1 
        for i in range(0,3,2):
            #validation checks to make sure that the valid moves are on the board
            if (self.column+2 >= 8) or (self.row-1+i <= -1) or (self.row-1+i>= 8):
                continue
            else:
                #checks to see if a piece is on the way and if that piece can be taken 
                if board.board[self.row-1+i][self.column+2] != 0:
                    if board.board[self.row-1+i][self.column+2].colour != self.colour:
                        Vmoves.append([self.row-1+i,self.column+2])
                else:
                    Vmoves.append([self.row-1+i,self.column+2])
                
     
         #right- 2 up down +- 1 
        for i in range(0,3,2):
            #validation checks to make sure that the valid moves are on the board
            if (self.column-2 <= -1) or (self.row-1+i <= -1) or (self.row-1+i>= 8):
                continue
            else:
                 #checks to see if a piece is on the way and if that piece can be taken 
                if board.board[self.row-1+i][self.column-2] != 0:
                    if board.board[self.row-1+i][self.column-2].colour != self.colour:
                        Vmoves.append([self.row-1+i,self.column-2])
                else:
                    Vmoves.append([self.row-1+i,self.column-2])

    
        return Vmoves


class Bishop(Piece):
    def Valid_moves(self,board):
        Vmoves = []
        #top right half of movemnt 
        for i in range(0,self.row) :
            if (0 <= self.column+i+1 <= 7): 
                if (0 <= self.row-i-1 <= 7):
                    if board.board[self.row-i-1][self.column+i+1] != 0:
                        if board.board[self.row-i-1][self.column+i+1].colour != self.colour: 
                            Vmoves.append([self.row-i-1,self.column+i+1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row-i-1,self.column+i+1])
                else: 
                    break
            else:
                 break
                
        #top left half moment 
        for i in range(0,self.row) :
            if (0 <= self.column-i-1 <= 7): 
                if (0 <= self.row-i-1 <= 7): 
                    if board.board[self.row-i-1][self.column-i-1] != 0:
                        if board.board[self.row-i-1][self.column-i-1].colour != self.colour: 
                            Vmoves.append([self.row-i-1,self.column-i-1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row-i-1,self.column-i-1])
                else: 
                    break
            else:
                 break

        #bottom left 
        for i in range(0,8-self.row) :
            if (0 <= self.column-i-1 <= 7): 
                if (0 <= self.row+i+1 <= 7): 
                    if board.board[self.row+i+1][self.column-i-1] != 0:
                        if board.board[self.row+i+1][self.column-i-1].colour != self.colour: 
                            Vmoves.append([self.row+i+1,self.column-i-1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row+i+1,self.column-i-1])
                else: 
                    break
            else:
                 break

        #bottom right 
        for i in range(0,8-self.row) :
            if (0 <= self.column+i+1 <= 7): 
                if (0 <= self.row+i+1 <= 7): 
                    if board.board[self.row+i+1][self.column+i+1] != 0:
                        if board.board[self.row+i+1][self.column+i+1].colour != self.colour: 
                            Vmoves.append([self.row+i+1,self.column+i+1])
                            break
                        else:
                            break
                    else:
                        Vmoves.append([self.row+i+1,self.column+i+1])
                else: 
                    break
            else:
                 break
                   
        return Vmoves


