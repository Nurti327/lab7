import pygame, os
pygame.init(); pygame.mixer.init()
playlist=["song1.mp3","song2.mp3","song3.mp3"]  # осы папкаға mp3 сал
playlist=[p for p in playlist if os.path.exists(p)]
if not playlist: print("MP3 файлдарды осы папкаға сал!"); raise SystemExit
i=0; pygame.mixer.music.load(playlist[i]); pygame.mixer.music.play()
import sys
print("P=Play, S=Stop, N=Next, B=Back, SPACE=Pause/Unpause")
scr=pygame.display.set_mode((600,200))
run=True; paused=False
while run:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: run=False
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_p: pygame.mixer.music.play(); paused=False
            elif e.key==pygame.K_s: pygame.mixer.music.stop(); paused=False
            elif e.key==pygame.K_SPACE:
                if paused: pygame.mixer.music.unpause()
                else: pygame.mixer.music.pause()
                paused=not paused
            elif e.key==pygame.K_n:
                i=(i+1)%len(playlist); pygame.mixer.music.load(playlist[i]); pygame.mixer.music.play(); paused=False
            elif e.key==pygame.K_b:
                i=(i-1)%len(playlist); pygame.mixer.music.load(playlist[i]); pygame.mixer.music.play(); paused=False
    scr.fill((245,245,245)); pygame.display.flip()
pygame.quit()