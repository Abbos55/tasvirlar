import os
import random
import math
import cv2
import numpy as np
import pygame

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
W, H = 720, 1000
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("coded.by.adri | Love in Code")
clock = pygame.time.Clock()

BG = (8, 5, 15)
FPS = 60
WAIT = 3
DRAW = 10
TEXT = 3
FINAL = 3
random.seed(42)
COLORS = [
    (255, 165, 205),
    (205, 165, 255),
    (145, 210, 255),
    (255, 215, 175),
    (255, 190, 225)
]

img = cv2.imread("love.jpg")
if img is None:
    raise FileNotFoundError("Image love.jpg not found")

ih, iw = img.shape[:2]
scale = min(610 / iw, 720 / ih)
nw, nh = int(iw * scale), int(ih * scale)
img = cv2.resize(img, (nw, nh))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (3, 3), 0)
edges = cv2.Canny(gray, 65, 150)
ox = (W - nw) // 2
oy = 205
ys, xs = np.where(edges > 0)
canvas = pygame.Surface((W, H), pygame.SRCALPHA)
font = pygame.font.SysFont("georgia", 32, italic=True)
QUOTE = "May Your Love Never End."

def sparkle(surface, x, y, color, size):
    pygame.draw.line(surface, color, (x - size, y), (x + size, y))
    pygame.draw.line(surface, color, (x, y - size), (x, y + size))
    if size > 2:
        s = int(size * 0.5)
        pygame.draw.line(surface, color, (x - s, y - s), (x + s, y + s))
        pygame.draw.line(surface, color, (x - s, y + s), (x + s, y - s))
    pygame.draw.circle(surface, (255, 255, 255), (x, y), max(1, size // 3))

points = list(zip(xs + ox, ys + oy))
random.shuffle(points)
total_points = len(points)
drawn_count = 0
frame = 0

wait_frames = int(WAIT * FPS)
draw_frames = int(DRAW * FPS)
text_frames = int(TEXT * FPS)
final_frames = int(FINAL * FPS)

running = True
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill(BG)

    if frame >= wait_frames and drawn_count < total_points:
        progress = min(1.0, (frame - wait_frames) / draw_frames)
        target_count = int(progress * total_points)
        for i in range(drawn_count, target_count):
            x, y = points[i]
            col = random.choice(COLORS)
            sz = random.randint(2, 4)
            sparkle(canvas, x, y, col, sz)
        drawn_count = target_count

    screen.blit(canvas, (0, 0))

    if frame >= wait_frames + draw_frames:
        t_frame = frame - (wait_frames + draw_frames)
        text_progress = min(1.0, t_frame / text_frames)
        char_count = int(text_progress * len(QUOTE))
        if char_count > 0:
            rendered_text = QUOTE[:char_count]
            text_surf = font.render(rendered_text, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=(W // 2, 120))
            screen.blit(text_surf, text_rect)

    pygame.display.flip()
    frame += 1

pygame.quit()
