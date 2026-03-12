import pygame
import sys
import requests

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
  
  pygame.display.flip()
  clock.tick(60) # 每秒最多執行 60 次 (FPS)