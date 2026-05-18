player1=input("enter the name of player1:")
player2=input("enter the name of player2:")
import pygame
pygame.init()
WIDTH=900
HEIGHT=700
font_size = 32
my_font = pygame.font.SysFont(None, font_size)
RADIUS=10
display=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("pong game😀😆😎😉")
running=True
sx=10
sy=10
cx=100
cy=200
RED=(255,0,0)
GREEN=(0,255,0)
YELLOW=(255,255,0)
OLO=(0,255,255)
BLUE=(0,0,255)
WHITE=(255,255,255)
GREY=(128,128,128)
BLACK=(0,0,0)
display.fill(BLACK)
clock=pygame.time.Clock()
paddle_left_x=10
paddle_left_y=300
paddle_right_x=875
paddle_right_y=300
paddle_left_change=0
paddle_right_change=0
paddle_speed=20
paddle_width=15
paddle_height=100
b=20
a=20
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_q:
                paddle_left_change=-paddle_speed
            if event.key==pygame.K_a:
                paddle_left_change=paddle_speed
            if event.key==pygame.K_UP:
                paddle_right_change=-paddle_speed
            if event.key==pygame.K_DOWN:
                paddle_right_change=paddle_speed
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_q:
                paddle_left_change=-0
            if event.key==pygame.K_a:
                paddle_left_change=0
            if event.key==pygame.K_UP:
                paddle_right_change=-0
            if event.key==pygame.K_DOWN:
                paddle_right_change=0
    paddle_left_y=paddle_left_y+paddle_left_change
    paddle_right_y=paddle_right_y+paddle_right_change
    clock.tick(60)
    cx+=sx
    cy+=sy
    if cx<RADIUS:
        sx=-sx
        b=b-1
    if cy<RADIUS:
        sy=-sy
    if cx+RADIUS>WIDTH:
        sx=-sx
        a=a-1
    if cy+RADIUS>HEIGHT:
        sy=-sy
    if paddle_left_y<0:
        paddle_left_y=0
    if paddle_right_y<0:
        paddle_right_y=0
    if paddle_left_y>HEIGHT-paddle_height:
        paddle_left_y=HEIGHT-paddle_height
    if paddle_right_y>HEIGHT-paddle_height:
        paddle_right_y=HEIGHT-paddle_height
    if paddle_left_x <= cx - RADIUS <= paddle_left_x + paddle_width:
        if paddle_left_y <= cy <= paddle_left_y + paddle_height:
            sx = -sx
            cx = paddle_left_x + paddle_width + RADIUS
    if cx + RADIUS >= paddle_right_x:
        if paddle_right_y < cy < paddle_right_y + paddle_height:
            sx = -sx
            cx = paddle_right_x - RADIUS
    if a==0:
        running=False
        print(f"{player1} got {b} points")
        print(f"{player2} got {a} points")
        print("So the winner is...")
        clock.tick(10)
        print(f"{player1}")
    if b==0:
        running=False
        print(f"{player1} got {b} points")
        print(f"{player2} got {a} points")
        print("So the winner is...")
        clock.tick(10)
        print(f"{player2}")
    display.fill(WHITE)
    pygame.draw.rect(display,BLACK,(paddle_left_x,paddle_left_y,paddle_width,paddle_height))
    pygame.draw.rect(display,BLACK,(paddle_right_x,paddle_right_y,paddle_width,paddle_height))
    pygame.draw.circle(display,BLACK,(cx,cy),RADIUS)
    display.blit(my_font.render(f"{player1}:{b}",True,BLACK), (10,0))
    display.blit(my_font.render(f"{player2}:{a}",False,BLACK), (700,0))
    pygame. display.update()
pygame.quit()