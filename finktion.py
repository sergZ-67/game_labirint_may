import pygame
from PIL import Image
import numpy as np
import random

def image_to_rects(image_path, target_size=(1400, 900), threshold=128):
    img = Image.open(image_path).convert('L')
    arr = np.array(img)
    walls = arr < threshold

    h_img, w_img = walls.shape
    scale_x = target_size[0] / w_img
    scale_y = target_size[1] / h_img

    prev_runs = {}
    rects = []

    for y in range(h_img):
        row = walls[y]
        runs = []
        x = 0
        while x < w_img:
            if row[x]:
                x0 = x
                while x < w_img and row[x]:
                    x += 1
                runs.append((x0, x - x0))
            else:
                x += 1

        current_runs = {}
        used_prev_keys = set()
        for x0, width in runs:
            key = (x0, width)
            if key in prev_runs:
                rect = prev_runs[key]
                rect[2] += 1
                current_runs[key] = rect
                used_prev_keys.add(key)
            else:
                current_runs[key] = [x0, y, 1]

        for key, rect in prev_runs.items():
            if key not in used_prev_keys:
                x0, y_start, height = rect
                px = int(round(x0 * scale_x))
                py = int(round(y_start * scale_y))
                pw = int(round(key[1] * scale_x))
                ph = int(round(height * scale_y))
                if pw > 0 and ph > 0:
                    rects.append(pygame.Rect(px, py, pw, ph))
        prev_runs = current_runs

    for key, rect in prev_runs.items():
        x0, y_start, height = rect
        px = int(round(x0 * scale_x))
        py = int(round(y_start * scale_y))
        pw = int(round(key[1] * scale_x))
        ph = int(round(height * scale_y))
        if pw > 0 and ph > 0:
            rects.append(pygame.Rect(px, py, pw, ph))

    return rects


def create_walls_one():
    walls_one = [
        pygame.Rect(200, 0, 20, 800),
        pygame.Rect(300, 100, 20, 800),
        pygame.Rect(400, 0, 20, 800),
        pygame.Rect(500, 100, 20, 800),
        pygame.Rect(600, 0, 20, 800),
        pygame.Rect(700, 100, 20, 800),
        pygame.Rect(800, 0, 20, 800),
        pygame.Rect(900, 100, 20, 800),
        pygame.Rect(1000, 0, 20, 800),
        pygame.Rect(1100, 100, 20, 800)
    ]
    return walls_one


def create_maze(grid_width=20, grid_height=12, cell_size=40):
    width = grid_width * 2 + 1
    height = grid_height * 2 + 1

    maze = [[True for _ in range(width)] for _ in range(height)]

    for y in range(1, height, 2):
        for x in range(1, width, 2):
            maze[y][x] = False

    def carve_passages_from(cx, cy):
        directions = [(2, 0), (-2, 0), (0, 2), (0, -2)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 < nx < width and 0 < ny < height and maze[ny][nx]:
                maze[cy + dy // 2][cx + dx // 2] = False
                maze[ny][nx] = False
                carve_passages_from(nx, ny)

    carve_passages_from(1, 1)

    # Меняем True и False местами:
    for y in range(height):
        for x in range(width):
            maze[y][x] = not maze[y][x]

    walls = []
    for y in range(height):
        for x in range(width):
            if maze[y][x]:
                rect = pygame.Rect(x * cell_size, y * cell_size, cell_size, cell_size)
                walls.append(rect)

    return walls