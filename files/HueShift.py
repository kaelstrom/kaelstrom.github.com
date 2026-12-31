import pygame, os, sys, time
#HueShift version 1.0

from random import randint
from math import sin

class Tile:
    def __init__(self):
        self.red_control = 0
        self.blue_control = 0
        self.color = ( 50, 50, 50 )
        self.colormod = (0,0,0)
        self.numred = 0
        self.numblue = 0
    def add_blue_piece(self, amount = 1):
        self.numblue += amount
    def add_red_piece(self, amount = 1):
        self.numred += amount
    def neutrality(self, repeat = 1):
        if self.red_control > 0 or self.blue_control > 0:
            if self.red_control > self.blue_control:
                self.red_control -= 1
            else:
                self.blue_control -= 1
        if repeat > 1:
            self.neutrality(repeat - 1) 
    def update_color(self):
        self.color = (self.colormod[0] + self.red_control*2 + 50, self.colormod[1] + 50, self.colormod[2] + self.blue_control*2 + 50)
    def draw(self, x, y, size, screen):
        self.box = pygame.Surface((size-3,size-3))
        self.box.fill(self.color)
        for red in range(self.numred):
            pygame.draw.circle(self.box, (50,50,50), ((10*red)%30+5,(red/3)*10+5), 4)
            pygame.draw.circle(self.box, (255,0,0), ((10*red)%30+6,(red/3)*10+6), 2)
        for blue in range(self.numblue):
            pygame.draw.circle(self.box, (50,50,50), ((10*blue)%30+35,(blue/3)*10+5), 4)
            pygame.draw.circle(self.box, (0,0,255), ((10*blue)%30+35,(blue/3)*10+5), 2)
        screen.blit(self.box, (x, y))
    def setcolormod(self, color):
        self.colormod = color
    def lowercolormod(self):
        self.colormod = (self.colormod[0], (self.colormod[1] * .9), self.colormod[2]) 

class Board:
    def __init__(self, size):
        self.row = []
        self.board = []
        self.tilesize = (SCREEN_SIZE / (size + 2))
        for y in range(size):
            for x in range(size):
                self.row.append(Tile())
            self.board.append(self.row)
            self.row = []
    def draw(self):
        for x in range(len(self.board)):
            for y in range(len(self.board[x])):
                self.board[x][y].draw((x+1)*self.tilesize, (y+1)*self.tilesize, self.tilesize, screen)
    def add_piece(self, turn, x, y):
        if turn == -1:
            self.board[x][y].add_blue_piece()
        else:
            self.board[x][y].add_red_piece()
    def advance_turn(self):
        for x in range(len(self.board)):
            for y in range(len(self.board[x])):
                self.board[x][y].neutrality()
                for j in range(10):
                    if self.board[x][y].numred > 0:
                        increase_red(self.board[x][y],2*self.board[x][y].numred)
                    if self.board[x][y].numblue > 0:
                        increase_blue(self.board[x][y],2*self.board[x][y].numblue)
                    for i in range(int((self.board[x][y].numred+3)/3)+gamestate.redsurgebonus)[1:]:
                        if x+i < len(self.board):
                            increase_red(self.board[x+i][y],2)
                        if y+i < len(self.board[x]):
                            increase_red(self.board[x][y+i],2)
                        if x-i >= 0:
                            increase_red(self.board[x-i][y],2)
                        if y-i >= 0:
                            increase_red(self.board[x][y-i],2)
                    for i in range(int((self.board[x][y].numblue+3)/3)+gamestate.bluesurgebonus)[1:]:
                        if x+i < len(self.board):
                            increase_blue(self.board[x+i][y],2)
                        if y+i < len(self.board[x]):
                            increase_blue(self.board[x][y+i],2)
                        if x-i >= 0:
                            increase_blue(self.board[x-i][y],2)
                        if y-i >= 0:
                            increase_blue(self.board[x][y-i],2)

class TopInterface:
    def __init__(self):
        self.box = pygame.Surface((SCREEN_SIZE,int(SCREEN_SIZE * .07)))
        self.box.fill((0,0,0))
    def drawme(self):
        pygame.draw.rect(self.box, (20,20,20), (int(SCREEN_SIZE * .05),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .2),int(SCREEN_SIZE * .06)))
        pygame.draw.rect(self.box, (255,0,0), (int(SCREEN_SIZE * .05),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .2*gamestate.redsurge),int(SCREEN_SIZE * .06)))
        pygame.draw.rect(self.box, (20,20,20), (int(SCREEN_SIZE * .75),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .2),int(SCREEN_SIZE * .06)))
        pygame.draw.rect(self.box, (0,0,255), (int(SCREEN_SIZE * .75),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .2*gamestate.bluesurge),int(SCREEN_SIZE * .06)))
        if gamestate.turn == 1:
            pygame.draw.rect(self.box, (255,0,0), (int(SCREEN_SIZE * .3),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .4),int(SCREEN_SIZE * .06)))
        else:
            pygame.draw.rect(self.box, (0,0,255), (int(SCREEN_SIZE * .3),int(SCREEN_SIZE * .005),int(SCREEN_SIZE * .4),int(SCREEN_SIZE * .06)))
        screen.blit(self.box, (0,int(SCREEN_SIZE * .01)))
        
class State:
    def __init__(self):
        self.box = pygame.Surface((int(SCREEN_SIZE * .6),int(SCREEN_SIZE * .1)))
        self.box.fill((10,10,10))
        self.box.set_alpha(200)
        self.box2 = pygame.Surface((int(SCREEN_SIZE * .4),int(SCREEN_SIZE * .3)))
        self.box2.fill((10,10,10))
        self.box2.set_alpha(200)
        self.redbox = pygame.Surface((int(SCREEN_SIZE * .05),int(SCREEN_SIZE * .6)))
        self.bluebox = pygame.Surface((int(SCREEN_SIZE * .05),int(SCREEN_SIZE * .6)))
        self.showing = 1
        self.turn = -1
        self.turn_number = 0
        self.running = True
        self.red_pot = 0
        self.blue_pot = 0
        self.presstimer = 0
        self.firingmissile = False
        self.firingbomb = False
        self.redsurgebonus = 0
        self.bluesurgebonus = 0
        self.redsurge = 0
        self.bluesurge = 0
        self.redsurgetimer = -1
        self.bluesurgetimer = -1
        self.redscore = 0
        self.bluescore = 0
        self.victor = ""
    def drawpots(self):
        self.redbox.fill((0,0,0))
        self.bluebox.fill((0,0,0))
        for red in range(self.red_pot):
            pygame.draw.circle(self.redbox, (50,50,50), ((10*red)%30+5,(red/3)*10+5), 4)
            pygame.draw.circle(self.redbox, (255,0,0), ((10*red)%30+6,(red/3)*10+6), 2)
        for blue in range(self.blue_pot):
            pygame.draw.circle(self.bluebox, (50,50,50), ((10*blue)%30+5,(blue/3)*10+5), 4)
            pygame.draw.circle(self.bluebox, (0,0,255), ((10*blue)%30+6,(blue/3)*10+6), 2)
        screen.blit(self.redbox, (int(SCREEN_SIZE*.02),int(SCREEN_SIZE*.1)))
        screen.blit(self.bluebox, (int(SCREEN_SIZE*.92),int(SCREEN_SIZE*.1)))
    def drawmenu(self):
        screen.blit(self.box, (int(SCREEN_SIZE*.2),int(SCREEN_SIZE*.2)))
        screen.blit(self.box2, (int(SCREEN_SIZE*.3),int(SCREEN_SIZE*.4)))
    def drawcolormenu(self):
        screen.blit(self.box, (int(SCREEN_SIZE*.2),int(SCREEN_SIZE*.2)))
        screen.blit(self.box2, (int(SCREEN_SIZE*.3),int(SCREEN_SIZE*.4)))
    def nextturn(self):
        self.turn *= -1
        if self.turn == -1:
            self.turn_number += 1
            income()
            board.advance_turn()
            surge()
            print "turn", self.turn_number, "red score", self.redscore, "bluescore", self.bluescore
            
def surge():
    gamestate.redsurge += (gamestate.bluescore/gamestate.redscore)*.13
    gamestate.bluesurge += (gamestate.redscore/gamestate.bluescore)*.13
    if gamestate.redsurge >= 1:
        gamestate.redsurge = 0
        gamestate.redsurgebonus = 1
        gamestate.redsurgetimer = 2
    if gamestate.redsurgebonus == 1:
        gamestate.redsurge = 0
        gamestate.redsurgetimer -= 1
        if gamestate.redsurgetimer < 1:
            gamestate.redsurgebonus = 0
    if gamestate.bluesurge >= 1:
        gamestate.bluesurge = 0
        gamestate.bluesurgebonus = 1
        gamestate.bluesurgetimer = 2
    if gamestate.bluesurgebonus == 1:
        gamestate.bluesurge = 0
        gamestate.bluesurgetimer -= 1
        if gamestate.bluesurgetimer < 1:
            gamestate.bluesurgebonus = 0
    
def income():
    redscore = 0
    bluescore = 0
    for x in board.board:
        for y in x:
            redscore += y.red_control
            bluescore += y.blue_control
            if y.red_control >= 40:
                gamestate.red_pot += 1
            if y.blue_control >= 40:
                gamestate.blue_pot += 1
    if redscore/bluescore > 3:
        gamestate.victor = "red"
    if bluescore/redscore > 3:
        gamestate.victor = "blue"
    gamestate.redscore = redscore
    gamestate.bluescore = bluescore

def increase_blue(tile, repeat = 1):
    tile.blue_control += 1
    if tile.blue_control > 100:
        tile.blue_control -= 1
    if tile.blue_control + tile.red_control > 100:
        tile.red_control -= 1
    if repeat > 1:
        increase_blue(tile, repeat - 1)
        
def increase_red(tile, repeat = 1):
    tile.red_control += 1
    if tile.red_control > 100:
        tile.red_control -= 1
    if tile.blue_control + tile.red_control > 100:
        tile.blue_control -= 1
    if repeat > 1:
        increase_red(tile, repeat - 1)
            
def draw_board():
    for x in board.board:
        for y in x:
            y.update_color()
            y.lowercolormod()
    board.draw()

def color_fun_rand():
    for x in board.board:
        for y in x:
            for i in range(randint(0,10)):
                y.increase_blue()
            for i in range(randint(0,10)):
                y.increase_red()
            for i in range(randint(0,3)):
                y.neutrality()

def color_fun_wave():
    for x in range(len(board.board)):
        for y in range(len(board.board[x])):
            for i in range(int((y*(y-x*(1+sin(2*time.clock())))/(BOARD_SIZE*.5)))):
                increase_red(board.board[x][y])
            for i in range(int((x*(x-y*(1-sin(2*time.clock())))/(BOARD_SIZE*.5)))):
                increase_blue(board.board[x][y])
            for i in range(randint(0,5)):
                board.board[x][y].neutrality()
            j = len(board.board) - y
            k = len(board.board[y]) - x
            for i in range(int((j*(j-k*(1+sin(2*time.clock())))/(BOARD_SIZE*.5)))):
                increase_red(board.board[x][y])
            for i in range(int((k*(k-j*(1-sin(2*time.clock())))/(BOARD_SIZE*.5)))):
                increase_blue(board.board[x][y])
            for i in range(randint(0,5)):
                board.board[x][y].neutrality()

def mouse_location():
    pos = pygame.mouse.get_pos()
    x = -1 + int((pos[0]*1.0 / SCREEN_SIZE) * (2 + BOARD_SIZE))
    y = -1 + int((pos[1]*1.0 / SCREEN_SIZE) * (2 + BOARD_SIZE))
    return (x, y)
    
def mouse_fill():
    pos = mouse_location()
    x = pos[0]
    y = pos[1] 
    for j in range(x-1, x+2):
        for k in range(y-1, y+2):
            if j >= 0 and j <= len(board.board)-1 and k >= 0 and k <= len(board.board[j])-1:
                board.board[j][k].setcolormod((0,50,0))
    if x >= 0 and x <= len(board.board)-1 and y >= 0 and y <= len(board.board[x])-1:
        board.board[x][y].setcolormod((0,200,0))
       
def start_match():
    gamestate.turn_number = 1
    gamestate.showing = 0
    board.add_piece(1, 0, BOARD_SIZE-1)
    board.add_piece(1, 0, BOARD_SIZE-1)
    board.add_piece(1, 0, BOARD_SIZE-1)
    board.add_piece(-1, BOARD_SIZE-1, 0)
    board.add_piece(-1, BOARD_SIZE-1, 0)
    board.add_piece(-1, BOARD_SIZE-1, 0)
    for i in range(100):
        clock.tick(200)
        board.advance_turn()
        draw_board()
        pygame.display.flip()
    gamestate.nextturn()
    
def bomb(pos):
    for x in range(3):
        for y in range(3):
            if 0 <= pos[0]+x-1 < BOARD_SIZE and 0 <= pos[1]+y-1 < BOARD_SIZE:
                tile = board.board[pos[0]+x-1][pos[1]+y-1]
                tile.numred -= 2
                tile.numblue -= 2
                if tile.numred < 0:
                    tile.numred = 0
                if tile.numblue < 0:
                    tile.numblue = 0
                
def missile(pos):
    tile = board.board[pos[0]][pos[1]]
    tile.numred -= 6
    if tile.numred < 0:
        tile.numred = 0
    tile.numblue -= 6
    if tile.numblue < 0:
        tile.numblue = 0

def ingame_click():
    pos = mouse_location()
    if 0 <= pos[0] < BOARD_SIZE and 0 <= pos[1] < BOARD_SIZE:
        if gamestate.firingmissile:
            gamestate.firingmissile = False
            missile(pos)
        elif gamestate.firingbomb:
            gamestate.firingbomb = False
            bomb(pos)
        elif gamestate.turn == 1 and gamestate.red_pot > 0 and board.board[pos[0]][pos[1]].numred < 18:
            board.add_piece(gamestate.turn, pos[0], pos[1])
            gamestate.red_pot -= 1
        elif gamestate.turn == -1 and gamestate.blue_pot > 0 and board.board[pos[0]][pos[1]].numblue < 18:
            board.add_piece(gamestate.turn, pos[0], pos[1])
            gamestate.blue_pot -= 1
    if gamestate.firingmissile == False and gamestate.turn == 1 and gamestate.red_pot == 0:
        gamestate.presstimer = 0
        gamestate.nextturn()
    if gamestate.firingmissile == False and gamestate.turn == -1 and gamestate.blue_pot == 0:
        gamestate.presstimer = 0
        gamestate.nextturn()

def inputhandler():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           pygame.quit()
           gamestate.running = False
           return
        if gamestate.turn_number == 0:
            if event.type == pygame.MOUSEBUTTONUP:
                pos = pygame.mouse.get_pos()
                if int(SCREEN_SIZE*.3) < pos[0] < int(SCREEN_SIZE*.7) and int(SCREEN_SIZE*.4) < pos[1] < int(SCREEN_SIZE*.7):
                    start_match()
        else:
            if event.type == pygame.MOUSEBUTTONUP:
                ingame_click()
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    gamestate.nextturn()
    if pygame.mouse.get_pressed()[0]:
        gamestate.presstimer += 1
    else:
        gamestate.presstimer = 0
    if pygame.mouse.get_pressed()[0] and gamestate.turn_number > 0 and gamestate.presstimer > 20:
        gamestate.presstimer = 15
        ingame_click()
    if gamestate.firingmissile == False and gamestate.firingbomb == False and gamestate.turn_number !=0 and pygame.key.get_pressed()[pygame.K_m]:
        if gamestate.turn == 1 and gamestate.red_pot >= 3:
            gamestate.red_pot -= 3
            gamestate.firingmissile = True
        if gamestate.turn == -1 and gamestate.blue_pot >= 3:
            gamestate.blue_pot -= 3
            gamestate.firingmissile = True
    if gamestate.firingmissile == False and gamestate.firingbomb == False and gamestate.turn_number !=0 and pygame.key.get_pressed()[pygame.K_b]:
        if gamestate.turn == 1 and gamestate.red_pot >= 6:
            gamestate.red_pot -= 6
            gamestate.firingbomb = True
        if gamestate.turn == -1 and gamestate.blue_pot >= 6:
            gamestate.blue_pot -= 6
            gamestate.firingbomb = True
        
def drawinghandler():
    if gamestate.showing == 0:
        mouse_fill()
    if gamestate.turn_number == 0:
        color_fun_wave()
    draw_board()
    if gamestate.showing == 1:
        gamestate.drawmenu()
    else:
        top.drawme()
        gamestate.drawpots()
    pygame.display.flip()
    if gamestate.victor == "red":
        gamestate.turn_number = 0
        gamestate.showing = 1
        print "red wins"
        pygame.quit()
        sys.exit(0)
    if gamestate.victor == "blue":
        gamestate.turn_number = 0
        gamestate.showing = 1
        print "blue wins"
        pygame.quit()
        sys.exit(0)

def run_game():
    while gamestate.running:
        clock.tick(50)
        inputhandler()
        if gamestate.running:
            drawinghandler()


print "Click the center box to start the game."
print "Click or hold the mouse to place pieces."
print "Each piece puts influence on the tile it's on, and each 3 pieces increases the range."
print "Each piece adds about 20% control per turn."
print "Once you control 40% of a tile, it will give you a piece each turn."
print "The top center bar shows whose turn it is."
print "The bars to the top left and right show a player's surge.  Once it fills, they will get a temporary influence on all tiles."
print "Press m to launch a missile. Missiles cost 3 and destroy 6 pieces from both players at a tile."
print "Press b to launch a bomb.  Bombs cost 6 and destroy 2 pieces from both players at each tile in a 3 by 3 grid."
print "Get 75% control to win!"

SCREEN_SIZE = 600
BOARD_SIZE = 6
pygame.init()
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
top = TopInterface()
clock = pygame.time.Clock()
board = Board(BOARD_SIZE)
gamestate = State()

run_game()


