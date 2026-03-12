import pygame
import sys
import requests

from request_for_api import get_joke

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("我的 API 數據面板")
clock = pygame.time.Clock()

# 建立字體工廠（None = 使用系統預設字體）
font_big = pygame.font.SysFont(None, 48)    # 大標題
font_mid = pygame.font.SysFont(None, 32)    # 中等文字
font_small = pygame.font.SysFont(None, 24)  # 小字說明

while True:
  
  for event in pygame.event.get():
    print(f"event = {event}")
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()
  
    # 畫面渲染
    screen.fill((20, 20, 35))  # 深藍灰背景

    # 標題文字
    title_surface = font_big.render("API Data Viewer", True, (100, 200, 255))
    screen.blit(title_surface, (50, 40))

    # 分隔線
    pygame.draw.line(screen, (60, 60, 80), (50, 100), (750, 100), 2)
  
    # API 回傳的資料文字
    api_text = get_joke()
    # print(f"api_text = {api_text}")
    hint_surface = font_mid.render(api_text, True, (200, 255, 200))
    screen.blit(hint_surface, (50, HEIGHT - 50))
  
    # 底部提示
    hint_surface = font_small.render("按下空白鍵重新抓取資料", True, (120, 120, 140))
    screen.blit(hint_surface, (50, HEIGHT - 50))
  
  pygame.display.flip()
  clock.tick(60) # 每秒最多執行 60 次 (FPS)