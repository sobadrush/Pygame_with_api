# -*- coding: utf-8 -*-

import requests

# 共享狀態（主執行緒讀，子執行緒寫）
joke_state = {
    "text": "正在載入資料...",
    "loading": False,
}

def fetch_joke_async():
    """在背景執行緒更新 joke_state"""
    joke_state["loading"] = True
    joke_state["text"] = "正在載入資料..."
    try:
        response = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            joke_state["text"] = f"{data['setup']} - {data['punchline']}"
        else:
            joke_state["text"] = f"伺服器錯誤：{response.status_code}"
    except requests.exceptions.RequestException:
        joke_state["text"] = "網路連線失敗，請檢查 WiFi"
    finally:
        joke_state["loading"] = False
