import pygame
from random import randint
from time import time

pygame.init()

BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
TURQUOISE = (0, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

scene = pygame.display.set_mode((500, 500))
scene.fill(TURQUOISE)
clock = pygame.time.Clock()


class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=TURQUOISE):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color
 
    def color(self, new_color):
        self.fill_color = new_color

    def fill(self):
        pygame.draw.rect(scene, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(scene, frame_color, self.rect, thickness)

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)
        

class Label(Area):
    def set_text(self, text, fsize=20, text_color=BLACK):
        self.text = text
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self, shift_x=0, shift_y=0):
        self.fill()
        scene.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

card_list = list()
x = 50

total_click = 0

header_time = Label(10, 10, 75, 25)
header_time.set_text('Время:', 30)
header_time.draw()

header_score = Label(400, 10, 75, 25)
header_score.set_text('Счёт:', 30)
header_score.draw()

timer = Label(10, 35, 35, 25)
timer.set_text('0', 30)
timer.draw()

score = Label(400, 35, 35, 25)
score.set_text('0', 30)
score.draw()

for i in range(4):
    card = Label(x, 100, 75, 125)
    card.outline(BLUE, 10)
    card.set_text('CLICK', 35)
    card_list.append(card)
    x += 115

wait = 0
start_time = time()
cur_time = start_time

while True:
    new_time = time()
    if new_time - cur_time >= 1:
        timer.set_text(str(int(new_time - start_time)), 30)
        timer.draw()

    if new_time - start_time >= 10:
        game_over = Label(0, 0, 500, 500, RED)
        game_over.set_text('GAME OVER!!!', 50)
        game_over.draw(150, 225)
        break

    if total_click == 5:
        game_win = Label(0, 0, 500, 500, GREEN)
        game_win.set_text('ТЫ KRASAVA!!!', 50)
        game_win.draw(150, 225)
        break
    
    if wait == 0:
        r_num = randint(0, 3)
        for i in range(4):
            card = card_list[i]
            card.color(YELLOW)
            if i == r_num:
                card.draw(3, 50)
            else:
                card.fill() 
        wait = 17
    else:
        wait -= 1
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            for i in range(4):
                if card_list[i].collidepoint(x, y):
                    if i == r_num:
                        card_list[i].color(GREEN)
                        total_click += 1
                    else:
                        card_list[i].color(RED)
                        total_click -= 1
                    card_list[i].fill()
                    score.set_text(total_click, 30)
                    score.draw()
            
            
    pygame.display.update()
    clock.tick(40)
pygame.display.update()



