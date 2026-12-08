# TAHAP 2 - Surface: langit, tanah, teks, dan siput yang bergerak
import os
import pygame
from sys import exit

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Pixel Runner')
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)

sky_surface = pygame.image.load('graphics/sky.png').convert()
ground_surface = pygame.image.load('graphics/ground.png').convert()

score_surf = test_font.render('My game', False, (64, 64, 64))
score_rect = score_surf.get_rect(center=(400, 50))

snail_surf = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_rect = snail_surf.get_rect(bottomright=(600, 300))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.blit(sky_surface, (0, 0))
    screen.blit(ground_surface, (0, 300))

    pygame.draw.rect(screen, '#c0e8ec', score_rect)       # kotak di belakang teks
    pygame.draw.rect(screen, '#c0e8ec', score_rect, 10)
    screen.blit(score_surf, score_rect)

    snail_rect.x -= 4                                     # siput bergerak ke kiri
    if snail_rect.right <= 0:
        snail_rect.left = 800                             # muncul lagi dari kanan
    screen.blit(snail_surf, snail_rect)

    pygame.display.update()
    clock.tick(60)
