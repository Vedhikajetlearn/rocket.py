import pygame,pyautogui,time

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("")

bg=pygame.image.load("galaxy.jpg")
bg=pygame.transform.scale(bg,(w,h))
rocket=pygame.transform.scale(pygame.image.load("rocket.png"),(300,300))
print (rocket)

rx,ry=w/2,100

while ry>0 and ry<h:
    ry+=1
    for e in pygame.event.get():
        # print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP:
                ry-=20
    screen.blit(bg,(0,0))
    keys=pygame.key.get_pressed()
    
    if keys[pygame.K_LEFT]:
        rx-=20
        print(keys)
    screen.blit(rocket,(rx,ry))
    pygame.display.update()