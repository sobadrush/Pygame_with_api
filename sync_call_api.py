import requests
import time

api_urls = [
  "https://official-joke-api.appspot.com/random_joke",
  "https://dog.ceo/api/breeds/image/random",
  "https://api.agify.io?name=steve",
  "https://randomuser.me/api/",
  "https://api.adviceslip.com/advice"
]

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
        return (end_time - start_time)
    else:
        print(f"伺服器錯誤：{response.status_code}")
  except:
    print("請求失敗")
  finally:
    end_time = time.time()
    print(f"\033[31m執行時間：{(end_time - start_time):.3f} 秒\033[0m")  # 紅色顯示


if __name__ == "__main__":
  elapsed_time = 0
  elapsed_time += fetchExternalApi(api_urls[0])
  elapsed_time += fetchExternalApi(api_urls[1])
  elapsed_time += fetchExternalApi(api_urls[2])
  elapsed_time += fetchExternalApi(api_urls[3])
  elapsed_time += fetchExternalApi(api_urls[4])
  print(f"\033[32m總執行時間：{elapsed_time:.3f} 秒\033[0m")  # 綠色顯示