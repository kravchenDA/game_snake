# Создать игру "Змейка", где змейка должна перемещаться по игровому полю и собирать еду, при этом увеличивая свою длину.
# Игра должна обрабатывать столкновения с границами поля и самой собой.

import pygame
import random
import time

WIDTH = 360
HEIGHT = 480
FPS = 30

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Змейка')
clock = pygame.time.Clock()
font = pygame.font.Font('../BurfordRusticBookBold.ttf', 50)
text_title = font.render('Змейка', True, (0, 0, 0))
title_x = (WIDTH - 160) // 2
title_y = (HEIGHT - 130) // 2

font = pygame.font.Font('../BurfordRusticBookBold.ttf', 20)
text_instructions = font.render('Нажмите любую клавишу', True, (0, 0, 0))
instructions_x = (WIDTH - 220) // 2
instructions_y = (HEIGHT + 10) // 2
BLOCK_SIZE = 20


def our_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, GREEN, [x[0], x[1], BLOCK_SIZE, BLOCK_SIZE])


def message(msg, color):
    mesg = font.render(msg, True, color)
    screen.blit(mesg, [WIDTH // 6, HEIGHT // 3])


def message_multiline(msg, color, y_start):
    lines = msg.split('\n')
    line_height = font.get_height() + 5

    for i, line in enumerate(lines):
        mesg = font.render(line, True, color)
        x_pos = (WIDTH - mesg.get_width()) // 2
        y_pos = y_start + i * line_height
        screen.blit(mesg, (x_pos, y_pos))


def your_score(score):
    value = font.render("Ваш счёт: " + str(score), True, BLUE)
    screen.blit(value, [5, 5])


def game():
    running = True
    game_close = False
    game_started = False

    snake_x, snake_y = WIDTH // 2, HEIGHT // 2
    speed_x, speed_y = 0, 0
    snake_list = []
    length_of_snake = 1
    food_x = random.randrange(0, WIDTH, BLOCK_SIZE)
    food_y = random.randrange(0, HEIGHT, BLOCK_SIZE)

    while running:

        # проигрыш
        while game_close:
            screen.fill((0, 0, 0))
            message_multiline(
                'Вы проиграли!\nНажмите Q для выхода\nили C для повторной игры',
                RED,
                y_start=HEIGHT // 3
            )
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                        game_close = False
                    if event.key == pygame.K_c:
                        game()

        # добавление заголовка и инструкции
        screen.fill((255, 255, 255))
        if not game_started:
            screen.blit(text_title, (title_x, title_y))
            screen.blit(text_instructions, (instructions_x, instructions_y))
        else:
            your_score(length_of_snake - 1)
            pygame.draw.circle(screen, RED, (food_x, food_y), BLOCK_SIZE // 4)
            our_snake(BLOCK_SIZE, snake_list)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # обработка событий мыши
            elif event.type == pygame.KEYDOWN:
                if not game_started and event.key in [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]:
                    game_started = True
                if event.key == pygame.K_UP:
                    speed_x = 0
                    speed_y = -BLOCK_SIZE // 2
                if event.key == pygame.K_DOWN:
                    speed_x = 0
                    speed_y = BLOCK_SIZE // 2
                if event.key == pygame.K_LEFT:
                    speed_x = -BLOCK_SIZE // 2
                    speed_y = 0
                if event.key == pygame.K_RIGHT:
                    speed_x = BLOCK_SIZE // 2
                    speed_y = 0

        # условие проигрыша
        if snake_x >= WIDTH or snake_x < 0 or snake_y >= HEIGHT or snake_y < 0:
            game_close = True

        snake_x += speed_x
        snake_y += speed_y

        # создаем список, в котором будет храниться показатель длины змейки при движениях
        snake_head = list()
        snake_head.append(snake_x)
        snake_head.append(snake_y)
        snake_list.append(snake_head)

        # удаляем первый элемент в списке длины змейки, чтобы она не увеличивалась сама по себе при движениях
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        if snake_head in snake_list[:-1]:
            game_close = True

        # создаём прямоугольники для головы и еды
        snake_head_rect = pygame.Rect(snake_x, snake_y, BLOCK_SIZE, BLOCK_SIZE)
        food_rect = pygame.Rect(food_x, food_y, BLOCK_SIZE, BLOCK_SIZE)

        if snake_head_rect.colliderect(food_rect):
            food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
            food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
            length_of_snake += 1
        clock.tick(15)

    pygame.quit()
    quit()


game()
