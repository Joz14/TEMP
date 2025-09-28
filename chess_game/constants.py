import pygame

#chess pieces 
#white 
whiteKing = pygame.transform.scale(pygame.image.load("assets/Chess_klt60.png"),(80,80))
whitePawn = pygame.transform.scale(pygame.image.load("assets/Chess_plt60.png"),(80,80))
whiteBishop = pygame.transform.scale(pygame.image.load("assets/Chess_blt60.png"),(80,80))
whiteKnight = pygame.transform.scale(pygame.image.load("assets/Chess_nlt60.png"),(80,80))
whiteRook = pygame.transform.scale(pygame.image.load("assets/Chess_rlt60.png"),(80,80))
whiteQueen = pygame.transform.scale(pygame.image.load("assets/Chess_qlt60.png"),(80,80))

#black
blackKing = pygame.transform.scale(pygame.image.load("assets/Chess_kdt60.png"),(80,80))
blackPawn = pygame.transform.scale(pygame.image.load("assets/Chess_pdt60.png"),(80,80))
blackBishop = pygame.transform.scale(pygame.image.load("assets/Chess_bdt60.png"),(80,80))
blackKnight = pygame.transform.scale(pygame.image.load("assets/Chess_ndt60.png"),(80,80))
blackRook = pygame.transform.scale(pygame.image.load("assets/Chess_rdt60.png"),(80,80))
blackQueen = pygame.transform.scale(pygame.image.load("assets/Chess_qdt60.png"),(80,80))

#colours 
LGRAY = 176,176,176
BLACK = 0,0,0
WHITE = 255,255,255
CREAM = 255,206,158
LIGHT_BROWN = 209,139,71
LBLUE = 60, 175, 207
DBLUE = 154, 191, 193
RED = 255,255,255
#square size in pixles 
SS = 80
#width and height of the window 
WIDTH , HIGHT = 640 , 640
#rows and columns of the chess board 
ROWS = 8
COLS = 8 


