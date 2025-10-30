import pygame, math, datetime
pygame.init()
W,H=500,500; C=(W//2,H//2)
s=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
run=True
def pt(r,deg):
    a=math.radians(deg); return C[0]+int(r*math.sin(a)), C[1]-int(r*math.cos(a))
while run:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: run=False
    now=datetime.datetime.now()
    sec=now.second; minute=now.minute; hour=now.hour%12+minute/60
    s.fill((255,255,255))
    pygame.draw.circle(s,(0,0,0),C,200,3)
    hx,hy=pt(90,hour*30);  pygame.draw.line(s,(0,0,0),C,(hx,hy),8)
    mx,my=pt(140,minute*6);pygame.draw.line(s,(30,30,200),C,(mx,my),6)
    sx,sy=pt(170,sec*6);   pygame.draw.line(s,(200,30,30),C,(sx,sy),3)
    pygame.display.flip(); clock.tick(60)
pygame.quit()