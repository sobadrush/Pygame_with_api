# Pygame with API

以 Pygame 為視覺化介面，搭配外部 REST API 資料抓取，示範同步、非同步（Threading）兩種 HTTP 呼叫模式的效能差異。

---

## 專案結構

```
Pygame_with_api/
├── main.py              # Pygame 主程式：顯示 API 笑話面板
├── request_for_api.py   # 共享狀態 + 背景執行緒抓取笑話
├── sync_call_api.py     # 同步呼叫 5 支 API（循序執行）
├── async_call_api.py    # 非同步呼叫 5 支 API（Threading 並行）
└── venv01/              # Python 虛擬環境
```

---

## 功能說明

### `main.py` — Pygame 笑話面板

- 啟動後自動向 [Official Joke API](https://official-joke-api.appspot.com/random_joke) 抓取一則笑話
- 按下 **空白鍵** 即可重新抓取（載入中忽略重複按壓）
- 使用 `threading.Thread` 在背景執行 HTTP 請求，不阻塞畫面渲染（60 FPS）
- 支援中文顯示（載入 macOS 內建 STHeiti 字型）

### `sync_call_api.py` — 同步呼叫示範

循序呼叫以下 5 支公開 API，逐一等待回應，並輸出每次請求耗時與總耗時：

| API | 說明 |
|-----|------|
| official-joke-api.appspot.com | 隨機英文笑話 |
| dog.ceo/api | 隨機狗狗圖片 URL |
| api.agify.io | 依名字預測年齡 |
| randomuser.me/api | 隨機使用者資料 |
| api.adviceslip.com | 隨機人生建議 |

### `async_call_api.py` — 非同步呼叫示範（Threading）

同樣呼叫上述 5 支 API，但以 `threading.Thread` **並行**發出所有請求，顯著縮短總等待時間，適合與同步版本對比學習。

### `request_for_api.py` — 共享狀態模組

主執行緒與子執行緒之間以 `joke_state` 字典共享資料：

```python
joke_state = {
    "text": "正在載入資料...",
    "loading": False,
}
```

---

## 環境需求

- Python 3.13+
- pygame
- requests

---

## 安裝與執行

```bash
# 啟動虛擬環境
source venv01/bin/activate

# 安裝相依套件（首次執行）
pip install pygame requests

# 執行 Pygame 面板
python main.py

# 執行同步呼叫比較
python sync_call_api.py

# 執行非同步呼叫比較
python async_call_api.py
```

---

## 操作說明

| 按鍵 | 動作 |
|------|------|
| 空白鍵 | 重新抓取一則笑話 |
| 關閉視窗 | 結束程式 |

---

## 學習重點

- **同步 vs. 非同步效能差異**：`sync_call_api.py` 總耗時 ≈ 各請求時間加總；`async_call_api.py` 總耗時 ≈ 最慢那一支請求
- **非阻塞 UI**：`main.py` 示範如何以 Thread + 共享狀態避免 HTTP 請求卡住畫面迴圈
- **Python Threading 基礎**：`Thread.start()`、`Thread.join()`、`daemon=True`
