import pygame
import os 
import csv
#imports the board class
from .board import *
from .constants import *
from .pieces import *
from .game import *
from .ai import *

#initlises python 
pygame.init()
#FPS constants is defined here insead of constants as it will only be 
#used in the main game loop and no where lese
FPS = 60
#create a window with the give witdth and height in constants
WIN = pygame.display.set_mode((WIDTH, HIGHT))
pygame.display.set_caption("Chess")
board = Board()
game = Game()


def coordstoindex(mousepos):
    x = mousepos[0]//SS
    y = mousepos[1]//SS
    return y,x 


def StartGame():
    pygame.time.wait(500)
    main(board,game)
    

def prescreen(board,game):

    run = True
    #initates the font
    font  = pygame.font.SysFont("Calibri", 30)
    #sets the field boxs 
    Name1 = pygame.Rect(220, 140, 60, 40)
    Name1_Selected = False
    Name2 = pygame.Rect(220, 340, 60, 40)
    Name2_Selected = False

    #sets the text colours and text values to ""
    ColourInactive = DBLUE
    ColourActive = LBLUE
    colour1 = ColourInactive
    colour2 = ColourInactive
    text1 = ""
    text2 = ""
    errortext = ""
    Type = ""

    #sets up the button boxs 
    enter = pygame.Rect(70, 520, 200, 40)
    lb = pygame.Rect(370, 520, 200, 40)
    #main loop
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
            #checks for a mouse down event 
            if event.type == pygame.MOUSEBUTTONDOWN:
                # if the user clicked on the name input rect.
                if Name1.collidepoint(event.pos):
                    # Toggle the active variable and colour.
                    Name1_Selected = not Name1_Selected
                    Name2_Selected = False
                # if the user clicked on the name 2 input rect 
                elif Name2.collidepoint(event.pos):
                    # Toggle the active variable and colour
                    Name2_Selected = not Name2_Selected
                    Name1_Selected = False
                #if the user clicked on the leadferboard button 
                elif lb.collidepoint(event.pos):
                    print("leaderboard")
                    run = False
                    Type = "Leaderboard"
                    break
                #if the user clicks on enter
                elif enter.collidepoint(event.pos):
                    #checks there is text in both boths 
                    if len(text1) == 0 or len(text2) == 0:
                        errortext = "Please Enter Both Names"    
                    else:
                        #stops the program 
                        run = False
                        Type = "Main"
                        print(Type)
                        #sets the game attributes to the users names
                        game.player1 = text1
                        game.player2 = text2
                        break
                else:
                    Name1_Selected = False
                    Name2_Selected = False

                # Change the current color of the input box.
                colour1 = ColourActive if Name1_Selected else ColourInactive
                colour2 = ColourActive if Name2_Selected else ColourInactive

            if event.type == pygame.KEYDOWN:
                #if the top box is selected 
                if Name1_Selected:
                    #removes the text being typed
                    if event.key == pygame.K_BACKSPACE:
                        text1 = text1[:-1]
                    else:
                        #adds the text thats being typed
                        text1 += event.unicode

                elif Name2_Selected:
                    if event.key == pygame.K_BACKSPACE:
                        text2 = text2[:-1]
                    else:
                        text2 += event.unicode
        
        ###DISPALYING
        WIN.fill(CREAM)
        #pygame functions to redner the text being typed
        surface1 = font.render(text1, True, colour1)
        surface2 = font.render(text2, True, colour2)
        width1 = max(200, surface1.get_width()+10)
        width2 = max(200, surface2.get_width()+10)
        Name1.w = width1
        Name2.w = width2
        WIN.blit(surface1, (Name1.x+5, Name1.y+5))
        WIN.blit(surface2, (Name2.x+5, Name2.y+5))
        
        #pygame setup for the error button
        Error = font.render((errortext),1,(240,10,10))
        Error_rect = Error.get_rect()
        Error_rect.center = 320,450
        WIN.blit(Error, Error_rect)

        #Text for Whites Name title 
        Player1Text = font.render(("White's Name"),1,RED)
        Player1Text_rect = Player1Text.get_rect()
        Player1Text_rect.center = 320,100
        WIN.blit(Player1Text, Player1Text_rect)

        #Text for blacks Name title 
        Player2Text = font.render(("Black's Name"),1,RED)
        Player2Text_rect = Player1Text.get_rect()
        Player2Text_rect.center = 320,300
        WIN.blit(Player2Text, Player2Text_rect)
        
        #draws the rectangles for the input boxs and the buttons
        pygame.draw.rect(WIN,colour1, Name1, 4)
        pygame.draw.rect(WIN,colour2, Name2, 4)
        pygame.draw.rect(WIN,LGRAY, enter, 0)
        pygame.draw.rect(WIN,LGRAY, lb, 0)

        #displays the text over the buttons for continue 
        entertext = font.render(("Continue"),1,RED)
        entertext_rect = entertext.get_rect()
        entertext_rect.center = 170,540
        WIN.blit(entertext, entertext_rect)

        #displays the text over the buttons for continue 
        leaderboards = font.render(("Leaderboards"),1,RED)
        leaderboards_rect = entertext.get_rect()
        leaderboards_rect.center = 437,540
        WIN.blit(leaderboards, leaderboards_rect)
        
        pygame.display.flip()

    if Type == "Main":
        main(board,game)
    elif Type == "Leaderboard":
        leaderboard(board,game)
        
    pygame.quit()

def leaderboard(board,game):
    #initalsies the font
    font  = pygame.font.SysFont("Calibri", 35)
    #gets the data 
    data = getleaderboard()
    #sets the colours 
    Winningcolour = 50, 168, 62
    Losingcolour = 184, 46, 46
    run = True
    #defines the rectangle for the back button
    backbutton = pygame.Rect(195, 465, 250, 70)
    #starts the main loop
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                break
            #checks if back button has been pressed 
            if event.type == pygame.MOUSEBUTTONDOWN:
                if backbutton.collidepoint(event.pos):
                    #returns to the prescreen
                    prescreen(board,game)

        WIN.fill(CREAM)
        #sets the title text 
        title = font.render(("LeaderBoard"),3,(30,30,30))
        title_rect = title.get_rect()
        title_rect.center = 320,50
        WIN.blit(title, title_rect)
        #sets the headings 
        body = font.render(("White      V     Black | Move Count "),1,(30,30,30))
        body_rect = body.get_rect()
        body_rect.center = 320,100
        WIN.blit(body, body_rect)
        #sets the back button text 
        back = font.render(("Back"),1,(255,255,255))
        back_rect = back.get_rect()
        back_rect.center = 320,500
        #drawns the back button and text
        pygame.draw.rect(WIN,LGRAY,backbutton,0)  
        WIN.blit(back, back_rect)
        #draws the table line. 
        line = font.render(("----------------------------------------------"),1,(30,30,30))
        line_rect = line.get_rect()
        line_rect.center = 320,125
        WIN.blit(line, line_rect)
        #manipulates the data
        for i in range (0,5):
            Winner = data[i][3]
            #find the winner to display the correct colour
            if Winner == "black":
                Colour1 = Losingcolour
                Colour2 = Winningcolour
            else:
                Colour2 = Losingcolour
                Colour1 = Winningcolour
            #renders the names to display, center line , moves and v 
            Name1 = font.render((data[i][2]),1,(Colour1))
            Name2 = font.render((data[i][1]),1,(Colour2))
            moves = font.render(("|       "+data[i][4]),1,(0,0,0))
            V =  font.render(("V"),1,(0,0,0))
            #centerse the text.
            Name1rect = Name1.get_rect()
            Name2rect = Name2.get_rect()
            Name1rect.center = 125,150 + (i*50)
            Name2rect.center = 310,150 + (i*50)
            #allignes the moves and V rectangles
            movesrect = 363,135 + (i*50)
            Vrect = 207,135 + (i*50)
            #blits all the objects 
            WIN.blit(Name1, Name1rect)
            WIN.blit(Name2, Name2rect)
            WIN.blit(moves, movesrect)
            WIN.blit(V, Vrect)
            

        
        info = font.render(("*Leaderboard shows winning user, colour and the total move count it took to win"),0.25,(30,30,30))
        new_size = (int(info.get_width() * 0.5)),(int(info.get_height() * 0.5))
        
        scaled_info_surface = pygame.transform.smoothscale(info, new_size)
        
        info_rect = scaled_info_surface.get_rect()
        info_rect.center = 320,425
        
        WIN.blit(scaled_info_surface, info_rect)
        pygame.display.flip()
    pygame.quit()


def main(board,game): 
    run = True 
    clock = pygame.time.Clock() 
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            #checks for a quit 
            if event.type == pygame.QUIT:
                run = False
                break
            #checks for a mouse buttom
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z:
                    board.deselect()
                    game.undomove(board)

            if event.type == pygame.MOUSEBUTTONDOWN:
                mousepos = pygame.mouse.get_pos()

                x,y = coordstoindex(mousepos)
                board.select(x,y,board,game)
   
                    
        #draws the checker board for every update
        board.draw_squares(WIN)
        board.draw_pieces(WIN)
        board.draw(WIN)
        pygame.display.update()

        #checks the game class for an update in the attributes 
        if game.Checkmate == True:
            #find the winning colour.
            colour = game.get_opposite_turn()
            if colour == "black":
                totalmoves = str(game.black_move_count)
            else:
                totalmoves = str(game.white_move_count)

            #creates a body and title text to be used in the end screen.
            Title = "Checkmate"
            Body = colour+" Wins in "+totalmoves+" moves"
            print(Body)
            print(Title)
            run = False #end the main game loop
            addleaderboard(game,colour) #adds the game to the leaderboard 
            pygame.time.wait(1500) #gives the user time to see the board before calling end screen
            endscreen(board,game,Title,Body)#calls the end screen function. 

        if game.Stalemate == True:
            #creates a body and title text to be used in the end screen.
            Title = "Stalemate"
            Body = "Its a Draw"
            run = False #end the main game loop
            addleaderboard(game,None) #adds the game to the leaderboard 
            pygame.time.wait(1500) #gives the user time to see the board before calling end screen
            endscreen(board,game,Title,Body)#calls the end screen function. 
    
    pygame.quit()


def addleaderboard(game,colour):

    #gets the attributes from the Game class
    user_name = Game.user_name
    player1 = game.player1
    player2 = game.player2

    #takes a colour parameter and finds the move count of the winner
    if colour == "black":
        movecount = game.black_move_count
    else:
        movecount = game.white_move_count
    #opens the database
    with open("data/new.csv","a") as f:
        #uses the csv ( comma seperated values ) module 
        writer = csv.writer(f)
        #writes the following variables into the coorsponding index of the database. user_name will be in index {0}
        f.write(('{0},{1},{2},{3},{4}\n'.format(user_name,player1,player2,colour,movecount )))
        f.close()

def getleaderboard():
    #opens the file as a data
    with open('data/new.csv', 'r') as data:
        reader = csv.reader(data)
        #splits the names and scores in to 2 and then sorts the scores in order 5 times 
        scores = sorted(reader, key=lambda line: int(line[4]), reverse=False)[0:5]
        return(scores)

def endscreen(board, game,text,body):
    
    run = True
    #initiates another game loop to display the new screen.
    while run:
        for event in pygame.event.get():
            #looks for a QUIT event 
            if event.type == pygame.QUIT:
                run = False
                
        WIN.fill(CREAM) #fills the screen in cream
        pygame.font.init() #initliases the pygame font method
        font  = pygame.font.SysFont("Calibri", 40) #sets the font type and size 40
        Title = font.render(text,1,BLACK) #renders the text that has been passed into the funciton  
        Body = font.render(body,1,BLACK) 
        #find the size and dimesions of the rectangles around the text and then centers them 
        Title_rect = Title.get_rect() 
        Body_rect = Body.get_rect()
        Title_rect.center = 320,320
        Body_rect.center = 320,380
        #blits the text onto the screen in the center of the rectangle prevously found
        WIN.blit(Title, Title_rect)
        WIN.blit(Body, Body_rect)
        #updates the disaply
        pygame.display.update()
    pygame.quit()

prescreen(board,game)


