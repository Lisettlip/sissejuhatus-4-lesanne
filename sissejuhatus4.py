import pygame, sys, random

pygame.init()

# värvid
red = [255, 0, 0]
lBlue = [153, 204, 255]

# ekraani seaded
screenX = 640
screenY = 480
screen = pygame.display.set_mode([screenX, screenY])
pygame.display.set_caption("Animeerimine")
clock = pygame.time.Clock()

# palli laadimine
ball = pygame.image.load("ball.png")

# palli algasukoht ja kiirus
ballX = 100
ballY = 100
speedX = 3
speedY = 4

# ruutude loomine
coords = []

for i in range(10):
    posX = random.randint(0, screenX - 20)
    posY = random.randint(0, screenY)
    speed = random.randint(1, 5)
    coords.append([posX, posY, speed])

gameover = False

while not gameover:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameover = True

    screen.fill(lBlue)

    # punased ruudud
    for i in range(len(coords)):
        pygame.draw.rect(screen, red, [coords[i][0], coords[i][1], 20, 20])

        coords[i][1] += coords[i][2]

        if coords[i][1] > screenY:
            coords[i][1] = random.randint(-40, -10)
            coords[i][0] = random.randint(0, screenX - 20)
            coords[i][2] = random.randint(1, 5)

    # palli kuvamine
    screen.blit(ball, (ballX, ballY))

    # palli liikumine
    ballX += speedX
    ballY += speedY

    # põrkamine äärtest
    if ballX > screenX - ball.get_rect().width or ballX < 0:
        speedX = -speedX

    if ballY > screenY - ball.get_rect().height or ballY < 0:
        speedY = -speedY

    pygame.display.flip()

pygame.quit()
sys.exit()