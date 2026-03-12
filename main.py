import pygame
import sys
import threading

from request_for_api import joke_state, fetch_joke_async

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("我的 API 數據面板")
clock = pygame.time.Clock()

# 載入支援中文的字型（STHeiti 為 macOS 內建 CJK 字型）
_CHINESE_FONT = "/System/Library/Fonts/STHeiti Medium.ttc"
font_big   = pygame.font.Font(_CHINESE_FONT, 48)    # 大標題
font_mid   = pygame.font.Font(_CHINESE_FONT, 32)    # 中等文字
font_small = pygame.font.Font(_CHINESE_FONT, 24)    # 小字說明

# 啟動時先抓一次資料
threading.Thread(target=fetch_joke_async, daemon=True).start()

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # 偵測按鍵：按下空白鍵就重新抓一則笑話（載入中則忽略）
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not joke_state["loading"]:
                    threading.Thread(target=fetch_joke_async, daemon=True).start()

    # 畫面渲染
    screen.fill((20, 20, 35))  # 深藍灰背景

    # 標題文字
    title_surface = font_big.render("API Data Viewer", True, (100, 200, 255))
    screen.blit(title_surface, (50, 40))

    # 分隔線
    pygame.draw.line(screen, (60, 60, 80), (50, 100), (750, 100), 2)

    # API 回傳的資料文字（直接讀共享狀態，每幀自動反映最新值）
    joke_surface = font_mid.render(joke_state["text"], True, (200, 255, 200))
    screen.blit(joke_surface, (50, HEIGHT - 150))

    # 底部提示
    hint_surface = font_small.render("按下空白鍵重新抓取資料", True, (120, 120, 140))
    screen.blit(hint_surface, (50, HEIGHT - 50))

    pygame.display.flip()
    clock.tick(60)  # 每秒最多執行 60 次 (FPS)
