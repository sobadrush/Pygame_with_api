# -*- coding: utf-8 -*-

# 測試 requests 查發 joke-api

import requests

response = requests.get(
    "https://official-joke-api.appspot.com/random_joke",
    timeout = 5 # 最多等 5 秒，若 5 秒沒回應，自動中斷並拋出 timeout 例外
)

print(f"dir(response) = {dir(response)}")

try:
  if response.status_code == 200:
    data = response.json()
    print(f"data = {data}")
  else:
    print(f"伺服器錯誤 statud_code: {response.status_code}")
except requests.exceptions.RequestException:
  print("網路連線失敗，請檢查 WIFI")