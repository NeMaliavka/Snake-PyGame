import pygame as pg
import random
pg.init()

cell = 30
cols = 20
rows = 20
panel = 60

width = cell * cols
height = cell * rows + panel

windows = pg.display.set_mode((width, height))
pg.display.set_caption('Змейка')

def new_apple(snake):
    while True:
        x = random.randint(0, cols-1)
        y = random.randint(0, rows - 1)
        if (x,y) not in snake:
            return x, y 

def reset_game():
    snake = [(10, 10)]
    score = 0
    apple = new_apple(snake)
    direction = (1, 0)
    return snake, score, apple, direction

def head_rotated(direction):
    if direction == (1,0):
        return head_img
    elif direction == (-1,0):
        return pg.transform.flip(head_img, True, False)
    elif direction == (0,-1):
        return pg.transform.rotate(head_img, 90)
    elif direction == (0,1):
            return pg.transform.rotate(head_img, -90)


bg_color = (240, 230, 200)
grid_color = (210, 200, 210)
btn = (248, 160, 200)
btn_hover = (255, 185, 225)
panel_color  = (250, 240, 210)
black = (50, 50, 50)

clock = pg.time.Clock()

move_timer = 0
move_delay = 150

apple_offset = 0
apple_dir = 1
apple_timer = 0 
apple_delay = 30

title_font = pg.font.SysFont('arial', 64, bold=True)
score_font = pg.font.SysFont('arial', 32, bold=True)
btn_font = pg.font.SysFont('arial', 36, bold=True)

status = 'menu'

start_btn = pg.Rect(width//2 - 110, height//2 + 20, 220, 80)

apple_img = pg.image.load('apple.png').convert_alpha()
apple_img = pg.transform.scale(apple_img,(cell, cell))

head_img = pg.image.load('head.png').convert_alpha()
head_img = pg.transform.scale(head_img, (cell, cell))

body_img = pg.image.load('body.png').convert_alpha()
body_img = pg.transform.scale(body_img, (cell, cell))

eat_sound = pg.mixer.Sound('sound.wav')
eat_sound.set_volume(0.5)

pg.mixer.music.load('music.mp3')
pg.mixer.music.set_volume(0.2)
pg.mixer.music.play(-1)

run = True
while run:
    dt = clock.tick(60)
    mouse_pos = pg.mouse.get_pos()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False
        if event.type == pg.MOUSEBUTTONDOWN and (status == 'menu' or status == 'game over') and start_btn.collidepoint(mouse_pos):
            status = 'play'
            snake, score, apple, direction = reset_game()

        if event.type == pg.KEYDOWN and status == 'play':
            if event.key == pg.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pg.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pg.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pg.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    windows.fill(bg_color)

    if status == 'menu' or status == 'game over':
        if start_btn.collidepoint(mouse_pos):
            btn_color = btn_hover
        else:
            btn_color = btn

        pg.draw.rect(windows, btn_color, start_btn)

        if status == 'menu':
            text = title_font.render('Змейка', True, black)
            btn_text = btn_font.render('СТАРТ', True, black)
        else: 
            text = title_font.render('GAME OVER', True, black)
            btn_text = btn_font.render('Играть снова', True, black)
        windows.blit(text, text.get_rect(center=(width//2, height//2 - 80)))
        windows.blit(btn_text, btn_text.get_rect(center=start_btn.center))

    elif status == 'play':
        move_timer += dt
        if move_timer >= move_delay:
            move_timer = 0
            head_x, head_y = snake[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)
            if (new_head[0] < 0 or new_head[0] >= cols
                or new_head[1] < 0 or new_head[1] >= rows
                or new_head in snake):
                status = 'game over'
            else:
                snake.insert(0, new_head)
                if new_head == apple:
                    score += 1
                    apple = new_apple(snake)
                    eat_sound.play()
                else:
                    snake.pop()

        for x in range(cols):
            for y in range(rows):
                pg.draw.rect(windows, grid_color, (x*cell, y*cell+panel, cell, cell), 1)
        pg.draw.rect(windows, panel_color, (0, 0, width, panel))

        text_score = score_font.render(f'Очки: {score}', True, black)
        windows.blit(text_score, (20, 14))

        apple_timer += dt
        if apple_timer >= apple_delay:
            apple_timer = 0
            apple_offset += apple_dir
            if apple_offset >= 10  or apple_offset <= 0:
                apple_dir = -apple_dir

        ax, ay = apple
        windows.blit(apple_img, (ax * cell, ay * cell + panel - apple_offset))

        for i,(x, y) in enumerate(snake): #[(10, 10)] ((0, (10,10)))
            if i == 0:
                windows.blit(head_rotated(direction), (x*cell, y*cell + panel))
            else:
                windows.blit(body_img, (x*cell, y*cell + panel))

    pg.display.flip()

pg.quit()     
