import pygame
pygame.init()
W,H=600,400; s=pygame.display.set_mode((W,H)); x,y=W//2,H//2; r=25; v=8
clock=pygame.time.Clock(); run=True
while run:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: run=False
    k=pygame.key.get_pressed()
    if k[pygame.K_UP] and y-r>0: y-=v
    if k[pygame.K_DOWN] and y+r<H: y+=v
    if k[pygame.K_LEFT] and x-r>0: x-=v
    if k[pygame.K_RIGHT] and x+r<W: x+=v
    s.fill((255,255,255)); pygame.draw.circle(s,(255,0,0),(x,y),r)
    pygame.display.flip(); clock.tick(60)
pygame.quit()