import pygame
pygame.init()

WIDTH=800
HEIGHT=800
TITLE="Match the following"

screen=pygame.display.set_mode((800,800))
screen.fill((255,255,255))
pygame.display.update()

subway_surfer=pygame.image.load("subway_surfer.png")
temple_run=pygame.image.load("temple_run.png")
ludo=pygame.image.load("ludo.png")
candy_crush=pygame.image.load("candy_crush.jpg")
screen.blit(subway_surfer,(200,600))
screen.blit(temple_run,(200,450))
screen.blit(ludo,(200,300))
screen.blit(candy_crush,(200,150))


font=pygame.font.SysFont("Times New Roman",36)
text1=font.render("Ludo",True,(0,0,0))
text2=font.render("candy_crush",True,(0,0,0))
text3=font.render("subway_surfer",True,(0,0,0))
text4=font.render("temple_run",True,(0,0,0))

screen.blit(text1,(400,600))
screen.blit(text2,(400,450))
screen.blit(text3,(400,300))
screen.blit(text4,( 400,150))
pygame.display.update()

while 1:
    event=pygame.event.poll()
    if event.type==pygame.MOUSEBUTTONDOWN:
        pos1=pygame.mouse.get_pos()
        pygame.draw.circle(screen,(0,0,0),(pos1),20,0)
        pygame.display.update()
    elif event.type==pygame.MOUSEBUTTONUP:
        pos2=pygame.mouse.get_pos()
        pygame.draw.line(screen,(0,0,0),(pos1),(pos2),5)
        pygame.draw.circle(screen,(0,0,0),(pos1),20,0)
        pygame.display.update()
