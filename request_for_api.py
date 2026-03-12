# -*- coding: utf-8 -*-

# 測試 requests 查發 joke-api

import requests

def get_joke():
    """取得隨機笑話"""
    api_text = "正在載入資料..."
    try:
        response = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=5 # 最多等 5 秒，若 5 秒沒回應，自動中斷並拋出 timeout 例外
        )
        if response.status_code == 200:
            print(f"成功取得資料: {response.json()}")
            api_text = f"{response.json()['setup']} - {response.json()['punchline']}"
            return api_text
        else:
            api_text = f"伺服器錯誤：{response.status_code}"
            return api_text
    except requests.exceptions.RequestException:
        api_text = "網路連線失敗，請檢查 Wi-Fi"
        return api_text
      

if __name__ == "__main__":
    joke_data = get_joke()
    print(joke_data)