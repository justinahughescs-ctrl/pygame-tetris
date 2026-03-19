import pygame, time, random
from pygame.locals import *

#traditional tetris has
#10 columns, 20 rows
#7 total pieces: O (square), I, L, J, S, Z, T

#Dimensions
ROW_HEIGHT = 20
COLUMN_LEN = 20
WIN_LENGTH = 200
WIN_HEIGHT = 400

#Coords for whenever a new piece is drawn
START_COORDS = (100, 0)

#Colors
LIGHT_BLUE = (0, 200, 255) # I
RED = (255, 0, 0) # Z
GREEN = (34, 139, 34) # S
YELLOW = (255, 252, 66) # O
PURPLE = (153, 0, 191) # T
DARK_BLUE = (53, 5, 247) # J
ORANGE = (250, 136, 5) # L
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (162, 162, 163)

class Piece(pygame.sprite.Sprite):
  def __init__(self, surface):
    pygame.sprite.Sprite.__init__(self)
    self.cur_piece = True
    self.surf = surface

  def set_cur_piece(self, is_cur):
    self.cur_piece = is_cur

  def is_cur(self):
    return self.cur_piece

class I_Piece(Piece, pygame.sprite.Sprite):
  '''Creates the I piece block'''
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN, ROW_HEIGHT * 4)) # 1 x 4 I piece
    #self.surf.fill(LIGHT_BLUE)
    self.image = pygame.image.load("I_piece.png").convert_alpha()
    #pygame.draw.rect(self.image, LIGHT_BLUE, pygame.Rect(0, 0, COLUMN_LEN, ROW_HEIGHT))
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)
    
    
  def draw(self, surface):
    surface.blit(self.image, self.rect)

class O_Piece(Piece, pygame.sprite.Sprite):
  '''Creates the O piece block'''
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN * 2, ROW_HEIGHT * 2)) # 2 x 2 square piece
    #self.surf.fill(YELLOW)
    self.image = pygame.image.load("O_piece.png").convert_alpha()
    #pygame.draw.rect(self.image, YELLOW, pygame.Rect(0, 0, COLUMN_LEN, ROW_HEIGHT))
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)

  def draw(self, surface):
    surface.blit(self.image, self.rect)

class T_Piece(Piece, pygame.sprite.Sprite):
  '''Creates the T piece block'''
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    self.surf = pygame.Surface((COLUMN_LEN * 3, ROW_HEIGHT * 2), pygame.SRCALPHA, 32) #Dimensions w/ Transparent background
    self.image = pygame.image.load("T_piece.png").convert_alpha()
    #pygame.draw.polygon(self.surf, PURPLE, ((0, 0), (COLUMN_LEN * 3, 0), (COLUMN_LEN * 3, ROW_HEIGHT),
    #(COLUMN_LEN * 2, ROW_HEIGHT), (COLUMN_LEN * 2, ROW_HEIGHT * 2), (COLUMN_LEN, ROW_HEIGHT * 2),
    #(COLUMN_LEN, ROW_HEIGHT), (0, ROW_HEIGHT)))
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image) #Creates a collision mask
  
  def draw(self, surface):
    surface.blit(self.image, self.rect)
  

class L_Piece(Piece, pygame.sprite.Sprite):
  '''Creates the L piece block'''
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN * 2, ROW_HEIGHT * 3), pygame.SRCALPHA, 32)
    self.image = pygame.image.load("L_piece.png").convert_alpha()
    #pygame.draw.polygon(self.surf, ORANGE, ((0,0), (COLUMN_LEN, 0), (COLUMN_LEN, ROW_HEIGHT * 2),
    #(COLUMN_LEN * 2, ROW_HEIGHT * 2), (COLUMN_LEN * 2, ROW_HEIGHT * 3), (0, ROW_HEIGHT * 3)))
    
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)
  '''
  def rotation(self):
    self.surf = pygame.Surface((COLUMN_LEN * 2, ROW_HEIGHT * 3), pygame.SRCALPHA, 32)

    pygame.draw.polygon(self.surf, ORANGE, ((0,0), (0, -abs(COLUMN_LEN)), (ROW_HEIGHT * 2, -abs(COLUMN_LEN)),
	  (ROW_HEIGHT * 2, -abs(COLUMN_LEN)), (ROW_HEIGHT * 3, -abs(COLUMN_LEN * 2)), (ROW_HEIGHT * 3, 0)))
  '''
  def draw(self, surface):
    surface.blit(self.image, self.rect)
  

class S_Piece(Piece, pygame.sprite.Sprite):
  def __init__(self):
    '''Creates the S piece block'''
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN * 3, ROW_HEIGHT * 2), pygame.SRCALPHA, 32)

    #pygame.draw.polygon(self.surf, GREEN, ((COLUMN_LEN, 0), (COLUMN_LEN * 3, 0), (COLUMN_LEN * 3, ROW_HEIGHT),
    #      (COLUMN_LEN * 2, ROW_HEIGHT), (COLUMN_LEN * 2, ROW_HEIGHT * 2), (0, ROW_HEIGHT * 2),
    #      (0, ROW_HEIGHT), (ROW_HEIGHT, COLUMN_LEN)))
    self.image = pygame.image.load("S_piece.png").convert_alpha()
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)
  
  def draw(self, surface):
    surface.blit(self.image, self.rect)
  

class Z_Piece(Piece, pygame.sprite.Sprite):
  def __init__(self):
    '''Creates the Z piece block'''
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN * 3, ROW_HEIGHT * 2), pygame.SRCALPHA, 32)
     
    #pygame.draw.polygon(self.surf, RED, ((0,0), (COLUMN_LEN * 2, 0), (COLUMN_LEN * 2, ROW_HEIGHT), 
    #       (COLUMN_LEN * 3, ROW_HEIGHT), (COLUMN_LEN * 3, ROW_HEIGHT * 2), (COLUMN_LEN, ROW_HEIGHT * 2),
    #       (COLUMN_LEN, ROW_HEIGHT), (0, ROW_HEIGHT)))
    self.image = pygame.image.load("Z_piece.png")
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)
  
  def draw(self, surface):
    surface.blit(self.image, self.rect)
  

class J_Piece(Piece, pygame.sprite.Sprite):
  def __init__(self):
    '''Creates the J piece block'''
    pygame.sprite.Sprite.__init__(self)
    #self.surf = pygame.Surface((COLUMN_LEN * 2, ROW_HEIGHT * 3), pygame.SRCALPHA, 32)

    #pygame.draw.polygon(self.surf, DARK_BLUE, ((COLUMN_LEN, 0), (COLUMN_LEN * 2, 0), (COLUMN_LEN * 2, ROW_HEIGHT * 3),
    #       (0, ROW_HEIGHT * 3), (0, ROW_HEIGHT * 2), (COLUMN_LEN, ROW_HEIGHT * 2)))
    self.image = pygame.image.load("J_piece.png").convert_alpha()
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)
  
  def draw(self, surface):
    surface.blit(self.image, self.rect)
  

def choose_piece():
  ''' 
     Choose from a range of ints and create a new piece corresponding
     to that number.
     O = 0 | I = 1 | L = 2 | T = 3 | S = 4 | Z = 5 | J = 6
  '''
  select = random.randrange(7) # choose the piece
  if select == 0:
    return O_Piece()
  elif select == 1:
    return I_Piece()
  elif select == 2:
    return L_Piece()
  elif select == 3:
    return T_Piece()
  elif select == 4:
    return S_Piece()
  elif select == 5:
    return Z_Piece()
  elif select == 6:
    return J_Piece()
  
  
def draw_grid(surface):
  '''Draws a grid 20 rows by 10 columns'''
  for i in range(20):
    pygame.draw.line(surface, GRAY, (0, ROW_HEIGHT * i), (WIN_LENGTH, ROW_HEIGHT * i))

  for i in range(10):
    pygame.draw.line(surface, GRAY, (COLUMN_LEN * i, 0), (COLUMN_LEN * i, WIN_HEIGHT))


def collision(single_piece, placed_pieces): # (current_piece, collide_list) -> (single_piece, placed_pieces)
  '''Checks if current piece is colliding with other pieces'''
  '''
  if placed_pieces == []:
     return False
  '''

  collide = pygame.sprite.groupcollide(single_piece, placed_pieces, False, False, pygame.sprite.collide_mask)
  if len(collide) >= 1:
    return True
  else:
    return False
  '''
  for piece in collision_list[::-1]:
    collide = pygame.sprite.collide_mask(current_piece, piece)
    if collide is not None: 
      return True
    else:
      return False
  '''

def rotation():
  ...


def main():
  pygame.init()
  screen = pygame.display.set_mode((WIN_LENGTH, WIN_HEIGHT))
  clock = pygame.time.Clock() # manages fps

  run = True 

  count = 0 # using this for the costant movement down

  # as score increases, level increases, which means the const down speed increases
  level = 1 

  placed_pieces = pygame.sprite.Group()
  piece_in_play = pygame.sprite.GroupSingle()

  piece_list = []
  collision_list = []
  test_list = []

  #Collision list for every 2 columns
  row_collision_list0 = []
  row_collision_list1 = []
  row_collision_list2 = []

  piece_list.append(O_Piece())
  piece_list.append(I_Piece())
  piece_list.append(L_Piece())
  piece_list.append(T_Piece())

  current_piece = choose_piece() #Generates a randomized piece
  current_piece.rect.x = START_COORDS[0]
  current_piece.rect.y = START_COORDS[1] 
  next_piece = choose_piece() #Generates the next randomized piece
  piece_in_play.add(current_piece)

  while run:
    
    pygame.time.delay(10)
    keys = pygame.key.get_pressed()

    if count > 20:
      count = 0
    
    for event in pygame.event.get():
      if event.type == QUIT:
        run = False
     
    if collision(piece_in_play, placed_pieces) == False: #collision_list -> placed_pieces
      #Moves piece down with down arrow key, doesn't exceed height - piece height
      if keys[K_DOWN] and current_piece.rect.y < WIN_HEIGHT - current_piece.rect.height:
        current_piece.rect.y += ROW_HEIGHT
      

      #Constant down movement for piece
      elif current_piece.rect.y <= WIN_HEIGHT - current_piece.rect.height:
        if count == (20 / level): # currently 20, was 50
          current_piece.rect.y += ROW_HEIGHT
          count = 0

      #Moves piece to the left with left arrow key, doesn't go below 0
      if keys[K_LEFT] and current_piece.rect.x > 0:
        current_piece.rect.x -= COLUMN_LEN

      #Moves piece to the right with right arrow key, doesn't exceed window length - piece width
      elif keys[K_RIGHT] and current_piece.rect.x < WIN_LENGTH - current_piece.rect.width:
        current_piece.rect.x += COLUMN_LEN

      if keys[K_z]:
        ...
#current_piece = L_Piece.rotation(current_piece)
        #current_piece.rect = pygame.transform.rotate(current_piece.rect, 90)
        #pygame.transform.flip(current_piece.surf)
#current_piece.rect = current_piece.surf.get_rect()
#       current_piece.rect.x = current_piece.rect.y
        
      
      elif keys[K_x]:
        pygame.transform.rotate(current_piece.surf, -90)
        current_piece.rect.x = start_coords[0]
        current_piece.rect.y = start_coords[1]
 
     
    screen.fill((0,0,0)) #Clearing the screen for movement

    draw_grid(screen)
    
#all_pieces.draw(screen)
    current_piece.draw(screen)

    #Overiding the piece with the new randomized piece when it hits the bottom
    if (current_piece.rect.y >= WIN_HEIGHT - current_piece.rect.height): 
      placed_pieces.add(current_piece)
      collision_list.append(current_piece)
      piece_in_play.add(current_piece)
  
      current_piece = next_piece
      next_piece = choose_piece()
      current_piece.rect.x = START_COORDS[0]
      current_piece.rect.y = START_COORDS[1]
      count = 0

    
    elif collision(piece_in_play, placed_pieces) == True: 
      #test_list = collision_list #//Only stacks back to back, doesn't stack out of order
      placed_pieces.add(current_piece)
      collision_list.append(current_piece)
      piece_in_play.add(current_piece)

      current_piece.rect.y -= ROW_HEIGHT
      current_piece = next_piece
      next_piece = choose_piece()
      current_piece.rect.x = START_COORDS[0]
      current_piece.rect.y = START_COORDS[1]
      count = 0
    
    for piece in collision_list:
      piece.draw(screen)

    count += 1
    pygame.display.update()
    clock.tick(20)

#Collision Problem: Only looks at the first thing in the collision_list, doesn't loop through the entirety

main()
pygame.quit()
