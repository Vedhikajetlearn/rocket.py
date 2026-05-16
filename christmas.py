import pygame,pyautogui,time

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("MERRY CHRISTMAS!")

bg=pygame.image.load("livingroom.png")
bg=pygame.transform.scale(bg,(w,h))
tree=pygame.transform.scale(pygame.image.load("christmastree.png"),(w/3,h/3))
partyhat=pygame.transform.scale(pygame.image.load("partyhat.png"),(300,300))
calendar=pygame.transform.scale(pygame.image.load("adventcalendar.png"),(500,500))
wreath=pygame.transform.scale(pygame.image.load("wreath.png"),(300,300))

while True:
    for e in pygame.event.get():
        # print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
    screen.blit(bg,(0,0))
    
    pygame.display.update()
    time.sleep(1)
    screen.blit(partyhat,(550,500))
    
    pygame.display.update()
    time.sleep(2)
    screen.blit(calendar,(-150+85,h/2+h/8-150))
    
    pygame.display.update()
    time.sleep(1)
    screen.blit(wreath,(w/2+w/8-60,h/9))
    
    pygame.display.update()
    time.sleep(1)
    screen.blit(tree,(w/2,h/2+50))
    
    
    
    pygame.display.update()
    time.sleep(2)