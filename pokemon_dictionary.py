import pygame
import sys, time
import requests
import io
import random

"""
  從指定 URL 抓取外部 API 資料
"""
def fetchExternalApi(_url):
  print(f"[fetchExternalApi] url = {_url}")
  start_time = time.time()
  try:
    response = requests.get(
        _url,
        timeout=5
    )
    
    end_time = time.time()
    
    if response.status_code == 200:
        data = response.json()
        print(f"data = {data}")
        return data
    else:
        print(f"伺服器錯誤：{response.status_code}")
  except:
    print("請求失敗")
  finally:
    end_time = time.time()
    print(f"\033[31m執行時間：{(end_time - start_time):.3f} 秒\033[0m")  # 紅色顯示


"""
  從圖片 URL 抓取圖片並轉換為 Pygame Surface  
"""
def transformImageToSurface(image_url):
    response = requests.get(image_url)
    image_bytes = response.content
    image_file = io.BytesIO(image_bytes)
    image_surface = pygame.image.load(image_file)  # 只傳入檔案物件
    image_surface = pygame.transform.scale(image_surface, (500, 500))  # 調整大小
    return image_surface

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

api_resp = fetchExternalApi("https://pokeapi.co/api/v2/pokemon/pikachu") # 抓取皮卡丘的資料

print(f"resp = {api_resp['name']}")
print(f"resp = {api_resp['height']}")
print(f"resp = {api_resp['weight']}")

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # 偵測按鍵：按下空白鍵就重新抓一則笑話（載入中則忽略）
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                api_resp = fetchExternalApi(f"https://pokeapi.co/api/v2/pokemon/{random.randint(1, 151)}") # 

    # 畫面渲染
    screen.fill((20, 20, 35))  # 深藍灰背景

    # 標題文字
    title_surface = font_big.render("寶可夢圖鑑", True, (100, 200, 255))
    screen.blit(title_surface, (50, 40))

    # 寶可夢資料
    name_surface = font_mid.render(f"名稱：{api_resp['name']}", True, (120, 120, 140))
    height_surface = font_mid.render(f"身高：{api_resp['height']}", True, (120, 120, 140))
    weight_surface = font_mid.render(f"體重：{api_resp['weight']}", True, (120, 120, 140))
    screen.blit(name_surface, (50, 120))
    screen.blit(height_surface, (50, 160))
    screen.blit(weight_surface, (50, 200))

    pokemon_image = transformImageToSurface(api_resp['sprites']['front_default'])
    screen.blit(pokemon_image, (200, 200))  # 顯示圖片

    # 分隔線
    pygame.draw.line(screen, (60, 60, 80), (50, 100), (750, 100), 2)

    # 底部提示
    hint_surface = font_small.render("按下空白鍵重新抓取資料", True, (120, 120, 140))
    screen.blit(hint_surface, (50, HEIGHT - 50))

    pygame.display.flip()
    clock.tick(60)  # 每秒最多執行 60 次 (FPS)
