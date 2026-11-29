import pygame as py
import random
import sys
import time
py.init()
width = 400
height = 600
screen = py.display.set_mode((width, height))
clock = py.time.Clock()
font = py.font.SysFont(None, 35)

red = [255, 0, 0]
green = [0, 255, 0]
dark_green = [0, 200, 0]
blue = [0, 0, 255]
purple = [128, 0, 128]
gray = [128, 128, 128]
black = [0, 0, 0]
white = [255, 255, 255]
gold = [255, 215, 0]

def draw_wall(color):
    wall_surf = py.Surface((51, 51), py.SRCALPHA).convert_alpha()
    wall_points = [(5, 0), (0, 5), (0, 45), (5, 50), (45, 50), (50, 45), (50, 5), (45, 0)]
    py.draw.polygon(wall_surf, color, wall_points)
    return wall_surf
def draw_bg(w, h, c_1, c_2):
    bg_surf = py.Surface((1, 2))
    bg_surf.set_at((0, 0), c_1)
    bg_surf.set_at((0, 1), c_2)
    grad_surf = py.transform.smoothscale(bg_surf, (w, h))
    return grad_surf.convert()
def draw_player(color):
    player_surf = py.Surface((18, 18), py.SRCALPHA).convert_alpha()
    player_points = [(9, 0), (18, 9), (9, 18), (0, 9)]
    py.draw.polygon(player_surf, color, player_points)
    return player_surf
def draw_enemy(color):
    enemy_surf = py.Surface((20, 20), py.SRCALPHA).convert_alpha()
    enemy_points = [(0, 0), (0, 20), (20, 20), (20, 0)]
    py.draw.polygon(enemy_surf, color, enemy_points)
    return enemy_surf
def draw_projectile(color):
    p_surf = py.Surface((30, 10), py.SRCALPHA).convert_alpha()
    p_points = [(0, 3), (0, 7), (25, 7), (25, 10), (30, 5), (25, 0), (25, 3)]
    py.draw.polygon(p_surf, color, p_points)
    return p_surf
def draw_particle(color):
    p_surf = py.Surface((4, 4), py.SRCALPHA).convert_alpha()
    p_points = [(0, 2), (2, 0), (4, 2), (2, 4)]
    py.draw.polygon(p_surf, color, p_points)
    return p_surf
def draw_goal(color):
    goal_surf = py.Surface((20, 100), py.SRCALPHA).convert_alpha()
    goal_points = [(5, 0), (15, 0), (20, 5), (20, 95), (15, 100), (5, 100), (0, 95), (0, 5)]
    py.draw.polygon(goal_surf, color, goal_points)
    return goal_surf
class Wall:
    def __init__(self, x, y, color):
        self.x, self.y = float(x), float(y)
        self.image = draw_wall(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = py.mask.from_surface(self.image)
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))
class Player:
    def __init__(self, x, y, color, controls):
        self.x, self.y = float(x), float(y)
        self.vel_x, self.vel_y = 0, 0
        self.color = color
        self.direction = 1
        self.speed = 1.5
        self.controls = controls
        self.image = draw_player(self.color)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = py.mask.from_surface(self.image)
    def key_input(self):
        keys = py.key.get_pressed()
        self.vel_x = 0
        self.vel_y = 0
        while 1:
            if keys[self.controls['left']]:
                self.direction = 1
                self.vel_x = -1 * self.speed * 60
                if keys[self.controls['up']]:
                    self.direction = 2
                    self.vel_y = -1 * self.speed * 60
                if keys[self.controls['down']]:
                    self.direction = 8
                    self.vel_y = self.speed * 60
                break
            if keys[self.controls['right']]:
                self.direction = 5
                self.vel_x = self.speed * 60
                if keys[self.controls['up']]:
                    self.direction = 4
                    self.vel_y = -1 * self.speed * 60
                if keys[self.controls['down']]:
                    self.direction = 6
                    self.vel_y = self.speed * 60
                break
            if keys[self.controls['up']]:
                self.direction = 3
                self.vel_y = -1 * self.speed * 60
            if keys[self.controls['down']]:
                self.direction = 7
                self.vel_y = self.speed * 60
            break
    def update(self):
        self.key_input()
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        for wall in walls:
            if self.rect.colliderect(wall):
                if self.vel_x < 0 and self.rect.centerx > wall.rect.right:
                    self.x -= self.vel_x * dt
                    self.rect.left = wall.rect.right
                elif self.vel_x > 0 and self.rect.centerx < wall.rect.left:
                    self.x -= self.vel_x * dt
                    self.rect.right = wall.rect.left
                if self.vel_y < 0 and self.rect.centery > wall.rect.bottom:
                    self.rect.top = wall.rect.bottom
                    self.y -= self.vel_y * dt
                elif self.vel_y > 0 and self.rect.centery < wall.rect.top:
                    self.rect.bottom = wall.rect.top
                    self.y -= self.vel_y * dt
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))
class E1:
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.vel_x, self.vel_y = 0, 0
        self.color = color
        self.speed = random.uniform(1, 2)
        self.image = draw_enemy(color)
        self.rect = self.image.get_rect(center = (x, y))
        self.mask = py.mask.from_surface(self.image)
    def update(self):
        if self.x < player.rect.centerx:
            self.vel_x = self.speed * 60
        elif self.x > player.rect.centerx:
            self.vel_x = -1 * self.speed * 60
        if self.y < player.rect.centery:
            self.vel_y = self.speed * 60
        elif self.y > player.rect.centery:
            self.vel_y = -1 * self.speed * 60
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        for wall in walls:
            offset_x = wall.rect.x - self.rect.x
            offset_y = wall.rect.y - self.rect.y
            if self.mask.overlap(wall.mask, (offset_x, offset_y)):
                if self.vel_x < 0 and self.rect.centerx > wall.rect.right:
                    self.rect.left = wall.rect.right
                    self.x = self.rect.x
                elif self.vel_x > 0 and self.rect.centerx < wall.rect.left:
                    self.rect.right = wall.rect.left
                    self.x = self.rect.x
                if self.vel_y < 0 and self.rect.centery > wall.rect.bottom:
                    self.rect.top = wall.rect.bottom
                    self.y = self.rect.y
                elif self.vel_y > 0 and self.rect.centery < wall.rect.top:
                    self.rect.bottom = wall.rect.top
                    self.y = self.rect.y
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))
class E2:
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.vel_x, self.vel_y = 0, 0
        self.color = color
        self.speed = random.uniform(2, 3)
        self.direction = random.randint(1, 4)
        self.image = draw_enemy(color)
        self.rect = self.image.get_rect(center = (x, y))
        self.mask = py.mask.from_surface(self.image)
    def update(self):
        if self.direction == 1:
            self.vel_x = self.speed * -60
        elif self.direction == 2:
            self.vel_y = self.speed * -60
        elif self.direction == 3:
            self.vel_x = self.speed * 60
        else:
            self.vel_y = self.speed * 60
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        for wall in walls:
            offset_x = wall.rect.x - self.rect.x
            offset_y = wall.rect.y - self.rect.y
            if self.mask.overlap(wall.mask, (offset_x, offset_y)):
                if self.vel_x < 0 and self.rect.centerx > wall.rect.right:
                    self.rect.left = wall.rect.right
                    self.x = self.rect.x
                elif self.vel_x > 0 and self.rect.centerx < wall.rect.left:
                    self.rect.right = wall.rect.left
                    self.x = self.rect.x
                if self.vel_y < 0 and self.rect.centery > wall.rect.bottom:
                    self.rect.top = wall.rect.bottom
                    self.y = self.rect.y
                elif self.vel_y > 0 and self.rect.centery < wall.rect.top:
                    self.rect.bottom = wall.rect.top
                    self.y = self.rect.y
                self.direction = random.randint(1, 4)
        if self.x < 0:
            self.x = 0
            self.direction = random.randint(1, 4)
        elif self.x > level_width + width:
            self.x = level_width + width
            self.direction = random.randint(1, 4)
        if self.y < 0:
            self.y = 0
            self.direction = random.randint(1, 4)
        elif self.y > level_height + height:
            self.y = level_height + height
            self.direction = random.randint(1, 4)
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))
class Projectile:
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.speed = 5 * 60
        self.vel_y, self.vel_x = 0, 0
        self.image_right = draw_projectile(color)
        if player.direction == 1:
            self.vel_x = self.speed * -1
            self.image = py.transform.rotate(self.image_right, 180)
        elif player.direction == 2:
            self.vel_x = self.speed * -1
            self.vel_y = self.speed * -1
            self.image = py.transform.rotate(self.image_right, 135)
        elif player.direction == 3:
            self.vel_y = self.speed * -1
            self.image = py.transform.rotate(self.image_right, 90)
        elif player.direction == 4:
            self.vel_x = self.speed
            self.vel_y = self.speed * -1
            self.image = py.transform.rotate(self.image_right, 45)
        elif player.direction == 5:
            self.vel_x = self.speed
            self.image = py.transform.rotate(self.image_right, 0)
        elif player.direction == 6:
            self.vel_x = self.speed * 1
            self.vel_y = self.speed * 1
            self.image = py.transform.rotate(self.image_right, 315)
        elif player.direction == 7:
            self.vel_y = self.speed
            self.image = py.transform.rotate(self.image_right, 270)
        elif player.direction == 8:
            self.vel_x = self.speed * -1
            self.vel_y = self.speed
            self.image = py.transform.rotate(self.image_right, 225)
        self.color = color
        self.rect = self.image.get_rect(center = (x, y))
        self.mask = py.mask.from_surface(self.image)
    def update(self):
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)
        for wall in walls:
            offset_x = wall.rect.x - self.rect.x
            offset_y = wall.rect.y - self.rect.y
            if self.mask.overlap(wall.mask, (offset_x, offset_y)):
                return False
        return True
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))
class Particle:
    def __init__(self, center_x, center_y, color):
        self.x = float(center_x)
        self.y = float(center_y)
        self.size = random.randint(5, 10)
        self.vel_x = random.uniform(-100, 100)
        self.vel_y = random.uniform(-100, 100)
        self.shrink_rate = random.uniform(6, 12)
        self.image = draw_particle(color)
    def update(self, dt):
        self.x += self.vel_x * dt
        self.y += self.vel_y * dt
        self.size -= self.shrink_rate * dt
    def draw(self, scroll_x, scroll_y):
        if self.size > 0:
            screen.blit(self.image, (round(self.x - scroll_x), round(self.y - scroll_y)))
class Goal:
    def __init__(self, x, y, color):
        self.x, self.y = float(x), float(y)
        self.image = draw_goal(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = py.mask.from_surface(self.image)
    def draw(self, scroll_x, scroll_y):
        screen.blit(self.image, (round(self.rect.x - scroll_x), round(self.rect.y - scroll_y)))

def explode(x, y, color):
    particles = []
    for _ in range(25):
        particles.append(Particle(x, y, color))
    return particles
def reset_game():
    x, y, scrollx, scrolly, gamestate, score = 100, level_height/2, 0, 0, 'playing', 0
    e1_list = []
    e2_list = []
    player_proj = []
    for i in range(15):
        spawn_e1 = random.randint(1, 2)
        e1_list.append(E1(random.randint(0, level_width + width), 0 if spawn_e1 == 1 else level_height + height, blue))
    for i in range(10):
        e2_list.append(E2(random.randint(0, level_width + width), 0 if spawn_e1 == 1 else level_height + height, purple))
    return x, y, scrollx, scrolly, gamestate, score, e1_list, e2_list, player_proj

level_width, level_height = 1000, 1000
controls = {'left': py.K_LEFT, 'right': py.K_RIGHT, 'up': py.K_UP, 'down': py.K_DOWN, 'shoot': py.K_SPACE}
player = Player(250, 250, red, controls)
player.x, player.y, scroll_x, scroll_y, gamestate, score, e1_list, e2_list, player_proj = reset_game()
walls = []
wall_count = 75
goal = Goal(level_width + width - 50, random.randint(0, level_height + height), gold)
for i in range(wall_count):
    walls.append(Wall(((level_width + width)/wall_count * i + random.randint(0, round((level_width+width)/wall_count))), random.randint(0, (level_height+width)), gray))
for wall in walls[:]:
    while 1:
        if not (wall.rect.colliderect(player)):
            break
        if not (wall.rect.colliderect(goal)):
            break
        wall.x += 10
        wall.y -= 10
player_proj = []
bg = draw_bg(width, height, green, purple)
counter = 0
shot_count = -5
particles = []

run = True
while run:
    keys = py.key.get_pressed()
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
        if event.type == py.KEYDOWN:
            if keys[player.controls['shoot']] and gamestate == 'playing' and counter - shot_count >= 15:
                player_proj.append(Projectile(player.rect.centerx, player.rect.centery, player.color))
                shot_count = counter

    dt = min(clock.tick(60) / 1000, 0.05)

    player_proj = [p for p in player_proj if p.update() == True]
    if gamestate == 'playing':
        counter += 1
        player.update()
        for e in e1_list[:]:
            e.update()
            for p in player_proj[:]:
                offset_x = p.rect.x - e.rect.x
                offset_y = p.rect.y - e.rect.y
                if e.mask.overlap(p.mask, (offset_x, offset_y)):
                    if e in e1_list:
                        e1_list.remove(e)
                    if p in player_proj:
                        player_proj.remove(p)
                    score += 1
                    particles.extend(explode(e.rect.centerx, e.rect.centery, e.color))
                    spawn_e1 = random.randint(1, 2)
                    e1_list.append(E1(random.randint(0, level_width + width), (0 if spawn_e1 == 1 else level_height + height), blue))
                    break
        for e in e2_list[:]:
            e.update()
            for p in player_proj[:]:
                offset_x = p.rect.x - e.rect.x
                offset_y = p.rect.y - e.rect.y
                if e.mask.overlap(p.mask, (offset_x, offset_y)):
                    if e in e2_list:
                        e2_list.remove(e)
                    if p in player_proj:
                        player_proj.remove(p)
                    score += 1
                    particles.extend(explode(e.rect.centerx, e.rect.centery, e.color))
                    spawn_e2 = random.randint(1, 2)
                    e2_list.append(E2(random.randint(0, level_width + width), (0 if spawn_e2 == 1 else level_height + height), purple))
                    break

        target_scroll_x = player.rect.x - (width // 2)
        target_scroll_y = player.rect.y - (height // 2)
        scroll_x += (target_scroll_x - scroll_x) // 10
        scroll_y += (target_scroll_y - scroll_y) // 10
        if scroll_x < 0:
            scroll_x = 0
        elif scroll_x > level_width:
            scroll_x = level_width
        if scroll_y < 0:
            scroll_y = 0
        elif scroll_y > level_height:
            scroll_y = level_height
        if player.x < 0:
            player.x = 1
        elif player.x > level_width + width:
            player.x = level_width + width
        if player.y < 0:
            player.y = 0
        elif player.y > level_height + height:
            player.y = level_height + height
        for e in e1_list:
            offset_x = e.rect.x - player.rect.x
            offset_y = e.rect.y - player.rect.y
            if player.mask.overlap(e.mask, (offset_x, offset_y)):
                gamestate = 'lose'
                particles.extend(explode(player.rect.centerx, player.rect.centery, player.color))
        offset_x = goal.rect.x - player.rect.x
        offset_y = goal.rect.y - player.rect.y
        if player.mask.overlap(goal.mask, (offset_x, offset_y)):
            gamestate = 'win'
            for e in e1_list[:]:
                e1_list.remove(e)
                particles.extend(explode(e.rect.centerx, e.rect.centery, e.color))
                score += 1
            for e in e2_list[:]:
                e2_list.remove(e)
                particles.extend(explode(e.rect.centerx, e.rect.centery, e.color))
                score += 1
        for e in e2_list:
            offset_x = e.rect.x - player.rect.x
            offset_y = e.rect.y - player.rect.y
            if player.mask.overlap(e.mask, (offset_x, offset_y)):
                gamestate = 'lose'
                particles.extend(explode(player.rect.centerx, player.rect.centery, player.color))
        text = font.render(f"Score: {score}", True, black)
    if gamestate == 'lose':
        if keys[py.K_r]:
            player.x, player.y, scroll_x, scroll_y, gamestate, score, e1_list, e2_list, player_proj = reset_game()
        text = font.render(f"Game over. Score: {score}", True, black)
    if gamestate == 'win':
        if keys[py.K_r]:
            player.x, player.y, scroll_x, scroll_y, gamestate, score, e1_list, e2_list, player_proj = reset_game()
        text = font.render(f"Game over. Score: {score}", True, black)
    for p in particles:
        p.update(dt)
    particles = [p for p in particles if p.size > 0]
    screen.blit(bg, (0, 0))
    for wall in walls:
        wall.draw(scroll_x, scroll_y)
    if gamestate == 'playing' or gamestate == 'win':
        player.draw(scroll_x, scroll_y)
    for e in e1_list:
        e.draw(scroll_x, scroll_y)
    for e in e2_list:
        e.draw(scroll_x, scroll_y)
    for p in player_proj:
        p.draw(scroll_x, scroll_y)
    for p in particles:
        p.draw(scroll_x, scroll_y)
    goal.draw(scroll_x, scroll_y)
    screen.blit(text, (10, 10))
    py.display.update()

py.quit()
sys.exit()