# Jack Kinder and Bennett Snelsire

# Initial setup, Jack
import pygame 

#initializes pygame so we can use it later
pygame.init() 

# Sets font and font size of 
font20 = pygame.font.SysFont('Arial', 30, bold = True)               

#Calling random that we can use later to have the paddles change to a random color
import random 

# Setting colors that we will use later on
BLACK = (0, 0, 0)
WHITE = (255, 255, 255) 
 
# Sets dimensions of the screen, Bennett
WIDTH = 900 
HEIGHT = 600 


# Sets display screen size and the name on the top of the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("PONG GAME") 

# Controls how fast the game is
clock = pygame.time.Clock()
FPS = 50



# Paddles, Jack
# Defines the paddles with variables that we can set later on
class Paddle:
    # the self.x = x stores the variables as intital characteristics of the paddle 
    def __init__(self, posx, posy, width, height, speed, color): 
        #sets position of paddle determined through the x axis 
        self.posx = posx 
        #sets position of paddle determined through the y axis
        self.posy = posy 
        #sets width of the paddle
        self.width = width 
        #sets height of the paddle 
        self.height = height 
        #sets speed of the paddle 
        self.speed = speed 
        #sets color of the paddle 
        self.color = color 
        # gives the dimensions of the hitbox to pygame
        self.playerRect = pygame.Rect(posx, posy, width, height) 
        # draws the paddles on screen
        self.player = pygame.draw.rect(screen, self.color, self.playerRect) 
 

    def display(self):
        self.player = pygame.draw.rect(screen, self.color, self.playerRect)                
    # Calculates the change in movement of the paddles
    def update(self, yFac):
    # position on y-axis plus the speed times the direction
        self.posy = self.posy + self.speed*yFac
        # keeps the paddles from going off the screen
        if self.posy <= 0:
            self.posy = 0
        elif self.posy + self.height >= HEIGHT:
            self.posy = HEIGHT-self.height
   
   # Updates position of paddles on the screen
        self.playerRect = pygame.Rect(self.posx, self.posy, self.width, self.height)
        
    # shows the score in the top corners of the screen
    def displayScore(self, text, score, x, y, color):
        # displays player name + whatever the score is
        text = font20.render(text+str(score), True, color)
        # sets a boundary so pygame knows the size of the text
        textRect = text.get_rect()
        # centers the text within the boundary defines above
        textRect.center = (x, y)
        # puts the score into the display so it is not a factor on the game
        screen.blit(text, textRect)
    # calculates the hitbox to see if there is a collision
    def getRect(self):
        return self.playerRect


# Ball class, Bennett
# Defines the ball with variables that can be used later to dictate how the ball moves and interacts with the rest of the game
class Ball:
    # gives the characteristics of the ball, which can be defined later by calling the function
    def __init__(self, posx, posy, radius, speed, color):
        # shows where on the x-axis the ball is
        self.posx = posx
        # same but for y axis
        self.posy = posy
        # size of the ball
        self.radius = radius
        # sets speed
        self.speed = speed
        # sets color
        self.color = color
        # ball is moving in a positive x direction
        self.xFac = 1
        # ball is moving in a negative y direction
        self.yFac = -1
        # draws the ball on the screen
        self.ball = pygame.draw.circle(
            screen, self.color, (self.posx, self.posy), self.radius)
        # makes sure the player only gets one point upon scoring
        self.firstTime = 1

# shows the ball on screen
    def display(self):
        self.ball = pygame.draw.circle(
            screen, self.color, (self.posx, self.posy), self.radius)

# updates the position of the ball
    def update(self):
        # the current position of the ball on the x-axis plus the speed multiplied by the direction on the x axis
        self.posx += self.speed*self.xFac
        # same but y-axis
        self.posy += self.speed*self.yFac

        #if the ball is at the bottom or top of the screen, reverse the direction on the y axis
        if self.posy <= 0 or self.posy >= HEIGHT:
            self.yFac *= -1
        # if the ball goes past the left paddle, add one point to the score
        if self.posx <= 0 and self.firstTime:
            self.firstTime = 0
            return 1
        # same for the right paddle
        elif self.posx >= WIDTH and self.firstTime:
            self.firstTime = 0
            return -1
        # if neither of those happen, do not add to the score
        else:
            return 0
    # puts the ball back in the middle after a goal is scored
    def reset(self):
        self.posx = WIDTH//2
        self.posy = HEIGHT//2
        self.xFac *= -1
        self.firstTime = 1
    # if the ball hits a paddle, move in the oposite x direction
    def hit(self):
        self.xFac *= -1
    # gets the hitbox so it can detect colisions
    def getRect(self):
        return self.ball

# Helper function to handle keyboard inputs and window closing, Jack
def keyPress(player1YFac, player2YFac):
    # Sets all the things that should happen when the game is running
    running = True
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # determines if a key is pressed and what command to run if one is
        elif event.type == pygame.KEYDOWN:
            # If the up key is pressed, move player 2 up
            if event.key == pygame.K_UP:
                player2YFac = -1
            # If the down key is pressed, move player 2 down
            elif event.key == pygame.K_DOWN:
                player2YFac = 1
            # If the w key is pressed, move player 1 up
            elif event.key == pygame.K_w:
                player1YFac = -1
            # If the s key is pressed, move player 1 down
            elif event.key == pygame.K_s:
                player1YFac = 1
                
        # Stops running the comand when the key is no longer being pressed
        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_UP, pygame.K_DOWN):
                player2YFac = 0
            if event.key in (pygame.K_w, pygame.K_s):
                player1YFac = 0
    # returns the status of all the events within the function            
    return running, player1YFac, player2YFac


# Game manager, Bennett
def gameManager():
    # Object setup
    player1 = Paddle(20, 0, 10, 100, 15, WHITE)
    player2 = Paddle(WIDTH - 30, 0, 10, 100, 15, WHITE)
    ball = Ball(WIDTH // 2, HEIGHT // 2, 10, 7, WHITE)
    
    players = [player1, player2]
    
    #score and paddle position on y-axis are set to 0
    player1Score, player2Score = 0, 0
    player1YFac, player2YFac = 0, 0

    # Starts runnning the game
    running = True
    while running:
        #sets screencolor to clakc
        screen.fill(BLACK)

        # Runs keyPress
        running, player1YFac, player2YFac = keyPress(player1YFac, player2YFac)

        # Detects collisions
        for player in players:
            if pygame.Rect.colliderect(ball.getRect(), player.getRect()):
                ball.hit()
                # everytime there is a collison between the paddle and ball, paddle color chnages to random
                player.color = (random.randint(0,255),
                               random.randint(0,255),
                               random.randint(0,255))
                # where we are thinking about putting player color

        # Updates positions of objects, Jack
        player1.update(player1YFac)
        player2.update(player2YFac)
        point_scored = ball.update()

        # Determines if a point was scored, who to give the point to, and resets the ball
        # Using characteristics of ball class to give instructions of what to do after a goal
        if point_scored == -1:
            player1Score += 1
            ball.reset()
        elif point_scored == 1:
            player2Score += 1
            ball.reset()

        # Displays everything
        player1.display()
        player2.display()
        ball.display()

        player1.displayScore("Player 1 : ", player1Score, 100, 20, WHITE)
        player2.displayScore("Player 2 : ", player2Score, WIDTH - 100, 20, WHITE)
        
        # Refreshes game screen and controls how fast ganme runs
        pygame.display.update()
        clock.tick(FPS)


# closes the game if the tab is closed
if __name__ == "__main__":
    gameManager()
    pygame.quit()


#Jack paragraph
''' My main contribution to this project was putting
together the paddles for each of the two players. I put together
variables I thought would be necessary for making the paddle
possible, which included position on the screen, width, height,
speed, and the color. I then made sure the movement of the paddles
was accounted for and kept them from going off the screen. The
position movements of the paddles for both player 1 and player 2
were made possible by implementing a def KeyPress that allowed
certain keys to control the movements of the paddles for the
players. I put together conditional statements to first determine
if a key is being pressed and what command to run if one is being
pressed, then to stop running the command when the key is no longer
being pressed. The keys for player 1 (left side of the screen) are
W (used to move the paddle up) and S (used to move the paddle down)
, while for player 2 they are the up and down arrows. Then,
lastly, I returned self.playerRect to see if there is a collision
between the ball and the paddle, and returned the status of all
keypress events within the function.'''

#Bennett paragraph
