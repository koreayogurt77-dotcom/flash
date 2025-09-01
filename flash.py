import pygame
import random
import time
import sys
import numpy as np
import colorsys

# -------------------------
# 난이도 데이터 (20급~20단)
# -------------------------
levels = [
    ("20급", 1, 3, 3.0), ("19급", 1, 3, 3.0), ("18급", 1, 5, 3.0),
    ("17급", 1, 8, 10.0), ("16급", 1, 10, 12.0), ("15급", 1, 12, 15.0),
    ("14급", 1, 15, 15.0), ("13급", 1, 20, 15.0), ("12급", 2, 10, 10.0),
    ("11급", 2, 15, 15.0), ("10급", 2, 2, 4.0), ("9급", 2, 3, 6.0),
    ("8급", 2, 4, 7.0), ("7급", 2, 5, 8.0), ("6급", 2, 6, 9.0),
    ("5급", 2, 7, 10.0), ("4급", 2, 8, 11.0), ("3급", 2, 10, 12.0),
    ("2급", 2, 12, 12.0), ("1급", 2, 15, 13.0), ("초단", 2, 15, 10.0),
    ("이단", 3, 4, 4.0), ("삼단", 3, 6, 5.0), ("4단", 3, 8, 6.0),
    ("오단", 3, 10, 7.0), ("육단", 3, 12, 8.0), ("칠단", 3, 15, 8.0),
    ("팔단", 3, 15, 6.0), ("구단", 3, 15, 4.5), ("십단", 3, 15, 3.0),
    ("11단", 3, 15, 2.8), ("12단", 3, 15, 2.6), ("13단", 3, 15, 2.4),
    ("14단", 3, 15, 2.2), ("15단", 3, 15, 2.0), ("16단", 3, 15, 1.9),
    ("17단", 3, 15, 1.8), ("18단", 3, 15, 1.7), ("19단", 3, 15, 1.6),
    ("20단", 3, 15, 1.5),
]

# -------------------------
# Pygame 초기화
# -------------------------
pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("플래시 암산 (20급~20단)")
font = pygame.font.SysFont("AppleGothic", 50, bold=False)
big_font = pygame.font.SysFont("AppleGothic", 60, bold=False)
clock = pygame.time.Clock()

# -------------------------
# 삑 소리 로드
# -------------------------
beep = pygame.mixer.Sound("beep.wav")

# -------------------------
# Rainbow color
# -------------------------
def rainbow_color(progress):
    r, g, b = colorsys.hsv_to_rgb(progress, 1, 1)
    return int(r*255), int(g*255), int(b*255)

# -------------------------
# 버튼 생성 (전체화면 배치, 회색)
# -------------------------
def draw_buttons():
    buttons = []
    rows = 5
    cols = 8
    margin_x = 20
    margin_y = 20
    button_width = (WIDTH - margin_x*(cols+1)) // cols
    button_height = (HEIGHT - margin_y*(rows+1)) // rows

    for idx, (name, d, n, sp) in enumerate(levels):
        row = idx // cols
        col = idx % cols
        x = margin_x + col * (button_width + margin_x)
        y = margin_y + row * (button_height + margin_y)
        rect = pygame.Rect(x, y, button_width, button_height)
        buttons.append((rect, name))
        # 버튼 색상: 회색 계열
        color = (180, 180, 180)
        pygame.draw.rect(screen, color, rect, border_radius=12)
        txt = font.render(name, True, (0,0,0))
        screen.blit(txt, (x + (button_width - txt.get_width())//2, y + (button_height - txt.get_height())//2))
    return buttons

# -------------------------
# 문제 실행 (기존 기능 그대로)
# -------------------------
def play_level(level):
    name, digits, count, total_time = level
    numbers = [random.randint(10**(digits-1), 10**digits - 1) for _ in range(count)]
    answer = sum(numbers)
    speed_per_number = total_time / count

    # 3초 카운트다운 (하얀 원)
    countdown_font = pygame.font.SysFont("AppleGothic", 200, bold=False)
    for i in range(3, 0, -1):
        screen.fill((0,0,0))
        radius = 120
        pygame.draw.circle(screen, (255,255,255), (WIDTH//2, HEIGHT//2), radius)
        txt = countdown_font.render(str(i), True, (0,0,0))
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - txt.get_height()//2))
        pygame.display.flip()
        beep.play()
        time.sleep(1)

    # 숫자 표시
    NEON_GREEN = (57, 255, 20)
    big_num_font = pygame.font.SysFont("malgungothic", 450, bold=False)
    for num in numbers:
        screen.fill((0,0,0))
        txt = big_num_font.render(str(num), True, NEON_GREEN)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - txt.get_height()//2))
        pygame.display.flip()
        beep.play()
        time.sleep(speed_per_number)

    # 정답 표시 전 5초 대기 + 레인보우 게이지바
    wait_time = 5.0
    t_wait = time.time()
    w, h = WIDTH, HEIGHT
    BLACK = (0,0,0)
    WHITE = (255,255,255)
    while time.time() - t_wait < wait_time:
        elapsed = time.time() - t_wait
        progress = elapsed / wait_time
        bar_width = int((w - 200) * progress)
        bar_height = 30
        color = rainbow_color(progress)

        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (100, h//2 - 15, w - 200, bar_height), 2)
        pygame.draw.rect(screen, color, (100, h//2 - 15, bar_width, bar_height))
        pygame.display.flip()
        clock.tick(60)

    # 정답 표시
    screen.fill((0,0,0))
    answer_text = str(answer)
    answer_font = pygame.font.SysFont("malgungothic", 300, bold=False)
    txt_surf = answer_font.render(answer_text, True, (57, 255, 20))
    padding = 40
    box_width = txt_surf.get_width() + padding * 2
    box_height = txt_surf.get_height() + padding * 2
    box_x = WIDTH // 2 - box_width // 2
    box_y = HEIGHT // 2 - box_height // 2
    pygame.draw.rect(screen, (255,255,255), (box_x, box_y, box_width, box_height), 5, border_radius=20)
    screen.blit(txt_surf, (WIDTH//2 - txt_surf.get_width()//2, HEIGHT//2 - txt_surf.get_height()//2))
    pygame.display.flip()
    time.sleep(3)

# -------------------------
# 메인 루프
# -------------------------
running = True
while running:
    screen.fill((50,50,50))
    buttons = draw_buttons()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            for rect, name in buttons:
                if rect.collidepoint(event.pos):
                    for lv in levels:
                        if lv[0] == name:
                            play_level(lv)

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
