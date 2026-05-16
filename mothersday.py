import pygame,pyautogui,time

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("HAPPY MOTHER'S DAY!!!!")

font1=pygame.font.SysFont("Arial",72)
font2=pygame.font.SysFont("Arial",18)
text1=font1.render("Happy mother's day!",0,"pink")
text2=font2.render("Enjoy your day!",1,"red")
text1=pygame.transform.rotate(text1,45)
text2=pygame.transform.rotate(text2,315)

bg1=pygame.image.load("houseparty.png")
bg1=pygame.transform.scale(bg1,(w,h))
deco=pygame.transform.scale(pygame.image.load("balloonarc.png"),(w/3,h/3))
gift=pygame.transform.scale(pygame.image.load("cardandgift.png"),(300,300))
while True:
    for e in pygame.event.get():
        # print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
    screen.blit(bg1,(0,0))
    
    pygame.display.update()
    time.sleep(1)
    screen.blit(deco,(w/2,h/4))
    
    pygame.display.update()
    time.sleep(2)
    
    screen.blit(text1,(200,200))
    pygame.display.update()
    time.sleep(3)
    
    screen.blit(gift,(w/3+150,h/2-30))
    
    pygame.display.update()
    time.sleep(2)
    
    screen.blit(text2,(300,200))
    pygame.display.update()
    time.sleep(3)