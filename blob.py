import pygame

pygame.init()
screen = pygame.display.set_mode((400, 500))


image = pygame.image.load('blobob.png')  

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((255, 255, 255))

    screen.blit(image, (50, 50))

    pygame.display.flip()

pygame.quit()