import pygame
from sys import exit
from random import randint

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        player_walk1 = pygame.image.load('graphics/player/player_walk1.png').convert_alpha()
        player_walk2 = pygame.image.load('graphics/player/player_walk2.png').convert_alpha()
        player_walk3 = pygame.image.load('graphics/player/player_walk3.png').convert_alpha()
        player_walk4 = pygame.image.load('graphics/player/player_walk4.png').convert_alpha()
        self.player_index = 4
        player_stand = pygame.image.load('graphics/player/player_stand.png').convert_alpha()
        self.player_jump = pygame.image.load('graphics/player/jump.png').convert_alpha()
        self.jump_sound = pygame.mixer.Sound('audio/jump.wav')        
        self.jump_sound.set_volume(0.15)
        self.player_walk = [player_walk1, player_walk2, player_walk3, player_walk4, player_stand]
        self.image = self.player_walk[self.player_index]
        self.rect = self.image.get_rect(midbottom = (70,300))
        self.player_gravity = 0

    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom == 300:
                    self.player_gravity = -15
                    self.jump_sound.play()

    def apply_gravity(self):
        if self.player_gravity < 9:
            if self.player_gravity > -1 and self.player_gravity < 1:
                self.player_gravity += 0.5
            else:
                self.player_gravity += 0.65

        self.rect.y += self.player_gravity
        if self.rect.bottom >= 300:
            self.rect.bottom = 300

    def reset(self):
        obstacle_group.empty()
        global noCollison 
        noCollison = False
        self.player_gravity = 0
        self.rect.midbottom = (80, 300)

    def animation(self):
        if menu is True:
            self.image = self.player_stand
            self.rect = self.image.get_rect(midbottom = (70,300))
        if self.rect.bottom < 300:
            self.image = self.player_jump
        else:
            self.player_index += 0.1
            if self.player_index > 4:
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]

    def update(self, reset):
        self.player_input()
        self.apply_gravity()
        self.animation()
        if reset is True:
            self.reset()

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        self.type = type
        if type == 'snail':
            self.snail1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
            self.snail2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
            self.frames = [self.snail1, self.snail2]
            y_pos = 300
        else:
            self.fly1 = pygame.image.load('graphics/fly/fly1.png').convert_alpha()
            self.fly2 = pygame.image.load('graphics/fly/fly2.png').convert_alpha()
            self.frames = [self.fly1, self.fly2]
            y_pos = randint(140,200)
        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900, 1200), y_pos))

    def animations(self):
        if self.type == 'snail':
            self.animation_index += 0.1
        else:
            self.animation_index += 0.2
        if self.animation_index > len(self.frames):
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]

    def destroy(self):
        if self.rect.x < -100:
            self.kill()

    def update(self):
        self.animations()
        if self.type == 'snail':
            self.rect.x -= (velocidade * 3)
        else:
            self.rect.x -= (velocidade * 4)
        self.destroy()

def score():
    current_time = pygame.time.get_ticks() - start_time
    score_surface = monobit.render(f'{current_time//100}m', False, (22, 23, 26))
    score_rect = score_surface.get_rect(center = (400, 40))
    pygame.draw.rect(screen, (255, 209, 0), score_rect.scale_by(1.1))
    pygame.draw.rect(screen, (255,209,0), score_rect)
    screen.blit(score_surface, score_rect)
    return current_time//100

def collisions():
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False) and noCollison is False:
        return True
    else:
        return False

# Variables:
velocidade = 1
start_time = 0
ground_x = 0
ground_x2 = 784
sky_x = 0
sky_x2 = 1070
menu = True
gameOver = False
noCollison = False

# Pygame:
pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption('Corridinha')
clock = pygame.time.Clock()

# Fontes:
monobit = pygame.font.Font('font/monobit.ttf', 50)
pixeltype = pygame.font.Font('font/pixeltype.ttf', 50)


# Background:
sky_surface = pygame.image.load('graphics/sky.png').convert()
ground_surface = pygame.image.load('graphics/ground.png').convert()
bgMusic = pygame.mixer.Sound('audio/choco-birds-run.mp3')
bgMusic.set_volume(0.3)     


# Game Over screen:
box_rect = pygame.Rect(200,50,400,300)
retry_surface = pygame.image.load('graphics/retry1.png').convert()
retry_rect = retry_surface.get_rect(center = (310, 270))
out_surface = pygame.image.load('graphics/out1.png').convert()
out_rect = out_surface.get_rect(center = (490, 270))
game_surface = pixeltype.render('Game', False, (230, 253, 255))
game_rect = game_surface.get_rect(center = (400, 110))
over_surface = pixeltype.render('Over!', False, (250, 253, 255))
over_rect = over_surface.get_rect(center = (400, 190))

# Criar evento:
timerBichos = pygame.USEREVENT + 1 # + 1 para não conflitar com pygame
timerBichosHard = pygame.USEREVENT + 2
timerAnimationSnail = pygame.USEREVENT + 3
timerAnimationFly = pygame.USEREVENT + 4

pygame.time.set_timer(timerBichos, 2500)
pygame.time.set_timer(timerBichosHard, 1200)


player = pygame.sprite.GroupSingle()
player.add(Player())
obstacle_group = pygame.sprite.Group()

# Game loop:
while True:
    # Eventos:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if menu is True:
                screen.blit(sky_surface, (sky_x,0))
                screen.blit(sky_surface, (sky_x2,0))
                screen.blit(ground_surface, (ground_x,300))
                screen.blit(ground_surface, (ground_x2,300))
                player.draw(screen)

                mensagemComecar_surface = monobit.render('Pressione espaço para começar!', False, (22, 23, 26))
                mensagemComecar_rect = mensagemComecar_surface.get_rect(center = (400, 40))
                pygame.draw.rect(screen, (255, 209, 0), mensagemComecar_rect.scale_by(1.1))
                pygame.draw.rect(screen, (255,209,0), mensagemComecar_rect)
                screen.blit(mensagemComecar_surface, mensagemComecar_rect)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        menu = False
                        bgMusic.play(loops = -1)
                        player_surface = pygame.image.load('graphics/player/player_walk1.png').convert_alpha()
                        start_time = pygame.time.get_ticks()
        if gameOver: 
            noCollison = True
            if event.type == pygame.MOUSEMOTION:
                if out_rect.scale_by(4).collidepoint(event.pos):
                    out_surface = pygame.image.load('graphics/out2.png').convert()
                else:
                    out_surface = pygame.image.load('graphics/out1.png').convert()
                if retry_rect.scale_by(4).collidepoint(event.pos):
                    retry_surface = pygame.image.load('graphics/retry2.png').convert()
                else:
                    retry_surface = pygame.image.load('graphics/retry1.png').convert()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if out_rect.scale_by(4).collidepoint(event.pos):
                    pygame.quit()
                    exit()
                if retry_rect.scale_by(4).collidepoint(event.pos):
                    gameOver = False
                    obstacle_rect_list = []
                    start_time = pygame.time.get_ticks()
                    velocidade = 1
                    reset = True
                    player.update(reset)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    gameOver = False
                    obstacle_rect_list = []
                    start_time = pygame.time.get_ticks()
                    velocidade = 1
                    reset = True
                    player.update(reset)


        if gameOver is False and menu is False:
            if score() <= 500:
                if event.type == timerBichos:
                    if randint(0,4) == 1:
                        obstacle_group.add(Obstacle('fly'))
                    else:
                        obstacle_group.add(Obstacle('snail'))
            if score() > 500:
                if event.type == timerBichosHard:
                    if randint(0,4) == 1:
                        obstacle_group.add(Obstacle('fly'))
                    else:
                        obstacle_group.add(Obstacle('snail'))


    if gameOver is False and menu is False:
        # Dificuldade:
        match score():
            case 0:
                velocidade = 1
            case 40:
                velocidade = 2
            case 200:
                velocidade = 3
            case 400:
                velocidade = 4
            case 800:
                velocidade = 5
            case 1000:
                velocidade = 8
            case _:
                pass
        
        # Background se movendo:
        screen.blit(sky_surface,(sky_x,0))
        sky_x -= velocidade * 1
        if sky_x <= -1070:
            sky_x = 1070
        screen.blit(sky_surface,(sky_x2,0))
        sky_x2 -= velocidade * 1
        if sky_x2 <= -1070:
            sky_x2 = 1070
        
        # Chão se movendo:
        screen.blit(ground_surface,(ground_x,300))
        ground_x -= velocidade * 3
        if ground_x <= -784:
            ground_x = 784
        screen.blit(ground_surface,(ground_x2,300))
        ground_x2 -= velocidade * 3
        if ground_x2 <= -784:
            ground_x2 = 784
        

        obstacle_group.draw(screen)
        obstacle_group.update()

        gameOver = collisions()

        player.draw(screen)
        reset = False
        player.update(reset)

        score()
    elif menu is False:
        pygame.draw.rect(screen, (35, 73, 117), box_rect)
        pygame.draw.rect(screen, (67, 0, 103), box_rect, 5)
        screen.blit(pygame.transform.scale_by(retry_surface, 4), retry_rect.scale_by(4))
        screen.blit(pygame.transform.scale_by(out_surface, 4), out_rect.scale_by(4))
        screen.blit(pygame.transform.scale_by(game_surface, 3), game_rect.scale_by(3))
        screen.blit(pygame.transform.scale_by(over_surface, 3), over_rect.scale_by(3))
    
    pygame.display.flip()
    pygame.display.update()
    clock.tick(60)