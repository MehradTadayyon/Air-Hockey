import pygame
import time

print('Mehrad Tadayyon')
print('Artin Safari')

def pos (a):
    if a<0:
        return -a
    return a


def area (score_1, score_2, font):

    darvaaze_len = 100

    screen.fill("gray")
    pygame.draw.rect(screen, (50,150,50), (50, 70, w, h))
    pygame.draw.line(screen, "black", (50, 70), (50 + w, 70),2)
    pygame.draw.line(screen, "black", (50 + w, 70), (50 + w, 70 + h),2)
    pygame.draw.line(screen, "black", (50 + w, 70 + h), (50, 70 + h),2)
    pygame.draw.line(screen, "black", (50, 70 + h), (50, 70),2)
    pygame.draw.line(screen,"white",(50 + w//2, 72 ),(50+w//2,668), 5 )

    pygame.draw.line(screen, (50,50,180), (50, 70 + h//2 - darvaaze_len//2), (50, 70 + h//2 + darvaaze_len//2),8)
    pygame.draw.line(screen, (180,50,50), (50 + w, 70 + h//2 - darvaaze_len//2), (50 + w, 70 + h//2 + darvaaze_len//2), 8)

    text1 = font.render("Player 1: " + score_1, True, (50, 50, 180))
    text2 = font.render("Player 2: " + score_2, True, (180, 50, 50))
    text3 = font.render('/', True, (0, 0, 0))

    screen.blit(text1, (310, 35))
    screen.blit(text2, (470, 35))
    screen.blit(text3, (450,35))

def handle_keyhold (iis_key_down,iis_key_down2,is_x_down, is_y_down):
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_t:
                iis_key_down = 1
            if event.key == pygame.K_g:
                iis_key_down = 2
            if event.key == pygame.K_b:
                iis_key_down = 3
            if event.key == pygame.K_v:
                iis_key_down = 4
            if event.key == pygame.K_c:
                iis_key_down = 5
            if event.key == pygame.K_d:
                iis_key_down = 6
            if event.key == pygame.K_e:
                iis_key_down = 7
            if event.key == pygame.K_r:
                iis_key_down = 8


            if event.key == pygame.K_x:
                is_x_down = 1
            if event.key == pygame.K_y:
                is_y_down = 1

            if event.key == pygame.K_KP_9:
                iis_key_down2 = 1
            if event.key == pygame.K_KP_6:
                iis_key_down2 = 2
            if event.key == pygame.K_KP_3:
                iis_key_down2 = 3
            if event.key == pygame.K_KP_2:
                iis_key_down2 = 4
            if event.key == pygame.K_KP_1:
                iis_key_down2 = 5
            if event.key == pygame.K_KP_4:
                iis_key_down2 = 6
            if event.key == pygame.K_KP_7:
                iis_key_down2 = 7
            if event.key == pygame.K_KP_8:
                iis_key_down2 = 8

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_KP_9 or event.key == pygame.K_KP_6 or  event.key == pygame.K_KP_3 or event.key == pygame.K_KP_2 or event.key == pygame.K_KP_1 or event.key == pygame.K_KP_4 or event.key == pygame.K_KP_7 or event.key == pygame.K_KP_8:
                iis_key_down2 = 0

            if event.key == pygame.K_x:
                is_x_down = 0
            if event.key == pygame.K_y:
                is_y_down = 0

            if event.key == pygame.K_t or event.key == pygame.K_g or  event.key == pygame.K_b or event.key == pygame.K_v or event.key == pygame.K_c or event.key == pygame.K_d or event.key == pygame.K_e or event.key == pygame.K_r:
                iis_key_down = 0

    return iis_key_down, iis_key_down2, is_x_down, is_y_down

def handle_v( vs, is_x_down, is_y_down, vx, vy):
  
    if is_x_down == 1:
        vs *= 1.01
        vx *= 1.01
        vy *= 1.01
    if is_y_down == 1:
        vs *= 0.99
        vx *= 0.99
        vy *= 0.99

  
    return vs, vx, vy


def player_1_handle(x1, y1,iis_key_down,vs2,dt):
    x11 = x1
    y11 = y1
    if iis_key_down == 1:
        x11 += vs2 * dt
        y11 -= vs2 * dt
    if iis_key_down == 2:
        x11 += vs2 * dt 
    if iis_key_down == 3:
        x11 += vs2 * dt
        y11 += vs2 * dt
    if iis_key_down == 4:
        y11 += vs2 * dt
    if iis_key_down == 5:
        x11 -= vs2 * dt
        y11 += vs2 * dt
    if iis_key_down == 6:
        x11 -= vs2 * dt
    if iis_key_down == 7:
        x11 -= vs2 * dt
        y11-= vs2 * dt
    if iis_key_down == 8:
        y11 -= vs2 * dt
    
    if w_side+1>=x11 or x11>=50 + w//2-2-40 :
        x11 = x1
    if h_side+1>=y11 or y11>=h_total-h_side-1-40:
        y11 = y1

    if ((y == y11 - r or y == y11 + r) and (x == x11 - r or x == x11 + r)):

        x11 = x1
        y11 = y1

    elif (y11-r<y<y1+40+r and pos((x11+20)-x)<=r+20):
        x11 = x1
        y11 = y1
        
    elif (x11-r<x<x11+40+r and pos((y11+20)-y)<=r+20):
        y11 = y1
        x11 = x1

    pygame.draw.rect(screen, (50,50,180), (x11,y11,40,40))

    return x11, y11

def player_2_handle(x2, y2,iis_key_down2,vs2,dt):
    x22 = x2
    y22 = y2
    if iis_key_down2 == 1:
        x22 += vs2 * dt
        y22 -= vs2 * dt
    if iis_key_down2 == 2:
        x22 += vs2 * dt 
    if iis_key_down2 == 3:
        x22 += vs2 * dt
        y22 += vs2 * dt
    if iis_key_down2 == 4:
        y22 += vs2 * dt
    if iis_key_down2 == 5:
        x22 -= vs2 * dt
        y22 += vs2 * dt
    if iis_key_down2 == 6:
        x22 -= vs2 * dt
    if iis_key_down2 == 7:
        x22 -= vs2 * dt
        y22-= vs2 * dt
    if iis_key_down2 == 8:
        y22 -= vs2 * dt
    
    if w_total//2+1>=x22 or x22>=50 + w-1-40:
        x22 = x2
    if h_side+1>=y22 or y22>=h_total-h_side-1-40:
        y22 = y2

    if ((y == y22 - r or y == y22 + r) and (x == x22 - r or x == x22 + r)):

        x22 = x2
        y22 = y2

    elif (y22<y<y22+40 and pos((x22+20)-x)<=r+20):
        x22 = x2
        y22 = y2
        
    elif (x22-r<x<x22+40+r and pos((y22+20)-y)<=r+20):
        x22 = x2
        y22 = y2

    pygame.draw.rect(screen, (180,50,50), (x22,y22,40,40))

    return x22, y22

def robot_handle(x2, y2, dt):
    x22 = x2
    y22 = y2
    
    if vx>0:
        if vy>0:
            dx = 850 - x
            dy = 670 - y
            tx = dx // (vx*dt)
            ty = dy // (vy*dt)

            if tx < ty:
                xs = 850
                ys = tx * vy*dt + y

            else:

                xs = ty * vx*dt + x
                ys = 670

            if xs < x2:
                x22 = x2 - vs*dt
                
            if xs > x2:
                x22 = x2 + vs*dt

            if ys < y2:
                y22 = y2 - vs*dt
                
            if ys > y2:
                y22 = y2 + vs*dt

        if vy<0:
            dx = 850 - x
            dy = y - 70
            tx = dx // vx
            ty = dy // vy

            if tx < ty:
                xs = 850
                ys = y + tx * vy*dt

            else:

                xs = ty * vx*dt + x
                ys = 70

            if xs < x2:
                x22 = x2 - vs*dt
                
            if xs > x2:
                x22 = x2 + vs*dt

            if ys < y2:
                y22 = y2 - vs*dt
                
            if ys > y2:
                y22 = y2 + vs*dt

    if vx<0:
        xs = 655
        ys = 350

        if xs < x2+20:
            x22 = x2 - vs*dt
                
        if xs > x2+20:
            x22 = x2 + vs*dt

        if ys < y2+20:
            y22 = y2 - vs*dt
                
        if ys > y2+20:
            y22 = y2 + vs*dt


    
    if w_total//2+1>=x22 or x22>=50 + w-1-40:
        x22 = x2
    if h_side+1>=y22 or y22>=h_total-h_side-1-40:
        y22 = y2

    if ((y == y22 - r or y == y22 + r) and (x == x22 - r or x == x22 + r)):

        x22 = x2
        y22 = y2

    elif (y22<y<y22+40 and pos((x22+20)-x)<=r+20):
        x22 = x2
        y22 = y2
        
    elif (x22-r<x<x22+40+r and pos((y22+20)-y)<=r+20):
        x22 = x2
        y22 = y2

    pygame.draw.rect(screen, (180,50,50), (x22,y22,40,40))

    return x22, y22

def ball_handle (w, h, r, x, y, x1, y1, x2, y2, vx, vy, dt):
    if (pos((y1+20)-y)<=r+20 and pos((x1+20)-x)<=r+20):
        if pos((x1+20)-(x-vx*dt))>r+20:
            vx = -vx
        if pos((y1+20)-(y-vy*dt))>r+20:
            vy = -vy

    elif (pos((x2+20)-x)<=r+20 and pos((y2+20)-y)<=r+20):
        if pos((y2+20)-(y-vy*dt))>r+20:
            vy = -vy
        if pos((x2+20)-(x-vx*dt))>r+20:
            vx = -vx


    if w+w_side-x <= r or x <= r + w_side :

        vx = -vx

    if h+h_side-y <= r or y <= r + h_side:
        vy = -vy
        
    x += vx * dt
    y += vy * dt


    pygame.draw.circle(screen, (100,50,180), (x, y), r)
    return x, y, vx, vy

def goal_handle (x, y, score_1, score_2, x1, y1, x2, y2):

    if x<=70 and 70 + h//2 - darvaaze_len//2<=y<=70 + h//2 + darvaaze_len//2:
        score_2 = str(int(score_2)+1)

        x = 225
        y = 370
        x1 = w_side+1 + 20
        y1 = 350
        x2 = 50 + w-1-40 - 20
        y2 = 350


        area(score_1, score_2, font)

        pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
        pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
        pygame.draw.circle(screen, (100,50,180), (x, y), r)
        pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )

        text = font2.render("Goal!!", True, (160, 50, 50))
        screen.blit(text, (370, 340))
        pygame.display.update()
        time.sleep(0.7)

        for i in range (1,4):
            area(score_1, score_2, font)

            pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
            pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
            pygame.draw.circle(screen, (100,50,180), (x, y), r)
            pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )

            text = font2.render(str(i), True, (20, 20, 20))
            screen.blit(text, (445, 350))
            pygame.display.update()
            time.sleep(1)

        area(score_1, score_2, font)

        pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
        pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
        pygame.draw.circle(screen, (100,50,180), (x, y), r)
        pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )

        
        text = font2.render("Go", True, (20, 20, 20))
        screen.blit(text, (430, 340))
        pygame.display.update()
        time.sleep(0.7)

    if x>=w+w_side-20 and 70 + h//2 - darvaaze_len//2<=y<=70 + h//2 + darvaaze_len//2:
        score_1 = str(int(score_1)+1)

        x = 675
        y = 370

        x1 = w_side+1+20
        y1 = 350
        x2 = 50 + w-1-40-20
        y2 = 350

        
        area(score_1, score_2, font)

        pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
        pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
        pygame.draw.circle(screen, (100,50,180), (x, y), r)
        pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )

        text = font2.render("Goal!!", True, (50, 50, 150))
        screen.blit(text, (370, 340))
        pygame.display.update()
        time.sleep(0.7)

        for i in range (1,4):
            area(score_1, score_2, font)

            pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
            pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
            pygame.draw.circle(screen, (100,50,180), (x, y), r)
            pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )

            text = font2.render(str(i), True, (20, 20, 20))
            screen.blit(text, (445, 350))
            pygame.display.update()
            time.sleep(1)

        area(score_1, score_2, font)

        pygame.draw.rect(screen, (180,50,50), (x2,y2,40,40))
        pygame.draw.rect(screen, (50,50,180), (x1,y1,40,40))
        pygame.draw.circle(screen, (100,50,180), (x, y), r)
        pygame.draw.line(screen,(50,150,50),(50 + w//2, 72 ),(50+w//2,668), 5 )
        
        text = font2.render("Go", True, (20, 20, 20))
        screen.blit(text, (430, 340))
        pygame.display.update()
        time.sleep(0.7)

    return score_1, score_2, x, y, x1, y1, x2, y2

def start(f):

    screen.fill('gray')

    f = 0

    font3 = pygame.font.Font( 'BAUHS93.TTF',50)
    font4 = pygame.font.Font( 'BAUHS93.TTF',20)

    text4 = font3.render("Air Hockey", True, (50, 50, 180))
    text5 = font4.render("By M.Td", True, (50, 50, 180))
    text6 = font4.render("Press '1' to start 1 player game", True, (50, 50, 180))
    text7 = font4.render("Press '2' to start 2 player game", True, (50, 50, 180))

    screen.blit(text4, (320, 270))
    screen.blit(text5, (570, 330))
    screen.blit(text6, (350, 470))
    screen.blit(text7, (350, 530))

    pygame.draw.rect(screen, (50,150,50), (340,460,300,40), 5)
    pygame.draw.rect(screen, (50,150,50), (340,520,300,40), 5)

    pygame.display.update()

    while f == 0:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    for i in range(1,4):
                        screen.fill('gray')

                        text4 = font3.render("Air Hockey", True, (50, 50, 180))
                        text5 = font4.render("By M.Td", True, (50, 50, 180))
                        text6 = font4.render(str(i) + ' seconds to start', True, (50, 50, 180))

                        screen.blit(text4, (320, 270))
                        screen.blit(text5, (570, 330))
                        screen.blit(text6, (350, 470))


                        pygame.draw.rect(screen, (50,150,50), (340,460,170,40), 5)

                        pygame.display.update()
                        time.sleep(1)
                        f = 1
                if event.key == pygame.K_2:
                    for i in range(1,4):
                        screen.fill('gray')

                        text4 = font3.render("Air Hockey", True, (50, 50, 180))
                        text5 = font4.render("By M.Td", True, (50, 50, 180))
                        text6 = font4.render(str(i) + ' seconds to start', True, (50, 50, 180))

                        screen.blit(text4, (320, 270))
                        screen.blit(text5, (570, 330))
                        screen.blit(text6, (350, 470))


                        pygame.draw.rect(screen, (50,150,50), (340,460,170,40), 5)

                        pygame.display.update()
                        time.sleep(1)
                        f = 2

    return f


is_key_down = 0
is_key_down2 = 0

w = 800
h = 600
w_side = 50
h_side = 70
w_total = w + w_side*2
h_total = h + h_side*2
darvaaze_len = 100

f= 0


is_x_down = 0
is_y_down = 0
vs = 100
vx = 100
vy = 100

dt = 0.01

x = 400
y = 300
r = 20

score_1 = '0'
score_2 = '0'



pygame.init()
screen = pygame.display.set_mode((w_total,h_total))

font = pygame.font.Font( 'BAUHS93.TTF',25)
font2 = pygame.font.Font( 'BAUHS93.TTF',60)
font3 = pygame.font.Font( 'BAUHS93.TTF',50)
font4 = pygame.font.Font( 'BAUHS93.TTF',20)

text4 = font2.render("Player 1 won!!", True, (50, 50, 180))
text5 = font2.render("Player 2 won!!", True, (180, 50, 50))

f = start(f)

area(score_1, score_2, font)
pygame.display.update()

x1 = 205
y1 = 350

x2 = 655
y2 = 350

while True:
    area(score_1, score_2, font)

    
    is_key_down,is_key_down2, is_x_down, is_y_down = handle_keyhold (is_key_down,is_key_down2, is_x_down, is_y_down)
    vs, vx, vy = handle_v(vs, is_x_down, is_y_down, vx, vy)

    
    x1,y1 = player_1_handle(x1,y1, is_key_down, vs, dt)

    if f==2:
        x2,y2 = player_2_handle(x2, y2, is_key_down2, vs, dt)
    elif f == 1:
        x2,y2 = robot_handle(x2, y2, dt)

    x, y, vx, vy = ball_handle(w, h, r, x, y, x1, y1, x2, y2, vx, vy, dt)

    score_1, score_2, x, y, x1, y1, x2, y2 = goal_handle(x, y, score_1, score_2, x1, y1, x2, y2)

    if score_1 == '10':
        screen.fill("gray")
        screen.blit(text4, (250, 370))
        pygame.display.update()
        time.sleep(6)
        break

    if score_2 == '10':
        screen.fill("gray")
        screen.blit(text5, (250, 370))
        pygame.display.update()
        time.sleep(6)
        break


    pygame.display.update()
    time.sleep(0.01)