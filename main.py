import pygame

pygame.init()

screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("PYgame_DZ")

icon = pygame.image.load('Kot.jpg')
pygame.display.set_icon(icon)

square = pygame.Surface((50, 170))
square.fill('Blue')

pygame.draw.circle(square, 'Red', (10, 80), 30)

myfont = pygame.font.Font('Fonts/Lato-BlackItalic.ttf', 40)
text_surface = myfont.render('Hello father', True, 'White')

player = pygame.image.load('Kot.jpg')

bg_color = (0, 0, 0)

running = True
while running:

    screen.fill(bg_color)

    screen.blit(square, (200, 0))
    screen.blit(square, (350, 0))
    screen.blit(text_surface, (10, 0))
    screen.blit(player, (0, 120))


    pygame.draw.circle(screen, 'Red', (280, 260), 30)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                bg_color = (255, 0, 0)
pygame.quit()
