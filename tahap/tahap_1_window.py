# TAHAP 1 - Membuat jendela game dan game loop
import os
import pygame
from sys import exit

# Pindah ke folder proyek supaya path gambar/audio selalu benar
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

pygame.init()
screen = pygame.display.set_mode((800, 400))   # ukuran jendela 800x400
pygame.display.set_caption('Pixel Runner')     # judul jendela
clock = pygame.time.Clock()                    # untuk mengatur FPS

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:          # tombol X ditekan
            pygame.quit()
            exit()

    # semua kode menggambar ditaruh di sini

    pygame.display.update()                    # tampilkan frame ke layar
    clock.tick(60)                             # maksimal 60 FPS
