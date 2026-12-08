# Pixel Runner - Game Python dengan Pygame

Tugas 1 Pemrograman Game. Game endless runner 2D yang dibuat mengikuti
video tutorial **"Learn Python by making a game"** dari Clear Code
(https://youtu.be/AY9MnQ4x3zk). Gambar, font, dan audio berasal dari repo
resmi Clear Code: https://github.com/clear-code-projects/UltimatePygameIntro

Repo hasil praktikum:
https://github.com/Muhamadfadil02/Tugas1-PemrogramanGame_Muhamadfadil_301250033

## Cara menjalankan di VS Code

1. Install Python 3.9+ dari https://www.python.org (centang "Add Python to PATH").
2. Buka folder ini di VS Code (File > Open Folder).
3. Buka terminal (Ctrl + `) lalu jalankan:

```bash
pip install -r requirements.txt
python main.py
```

Kontrol: tekan **SPASI** untuk mulai dan melompat. Hindari siput dan lalat.

## Tahap pengerjaan (tiap tahap = 1 commit)

| Tahap | File | Materi |
|-------|------|--------|
| 1 | `tahap/tahap_1_window.py` | Jendela, game loop, FPS |
| 2 | `tahap/tahap_2_surface.py` | Surface, teks, rect, siput bergerak |
| 3 | `tahap/tahap_3_player.py` | Pemain, gravitasi, lompat, collision |
| 4 | `tahap/tahap_4_game_state.py` | Skor, layar intro/game over |
| 5 | `tahap/tahap_5_obstacle_animasi.py` | Timer, banyak rintangan, animasi |
| 6 | `main.py` | Versi final: class Sprite, Group, audio |

Setiap file tahap bisa dijalankan sendiri, contoh: `python tahap/tahap_3_player.py`.

## Struktur folder

```
pixel-runner-game/
├── main.py            <- game final
├── tahap/             <- versi bertahap (untuk riwayat commit)
├── graphics/  font/  audio/
├── requirements.txt
└── TUTORIAL.pdf       <- panduan langkah demi langkah
```
