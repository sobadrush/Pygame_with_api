# Pygame with API

以 Pygame 為視覺化介面，搭配外部 REST API 資料抓取，示範同步、非同步（Threading）兩種 HTTP 呼叫模式的效能差異。

---

## 專案結構

```
Pygame_with_api/
├── main.py                  # Pygame 主程式：顯示 API 笑話面板
├── request_for_api.py       # 共享狀態 + 背景執行緒抓取笑話
├── sync_call_api.py         # 同步呼叫 5 支 API（循序執行）
├── async_call_api.py        # 非同步呼叫 5 支 API（Threading 並行）
├── pokemon_dictionary.py    # 寶可夢圖鑑：整合 PokéAPI 的互動面板
└── venv01/                  # Python 虛擬環境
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

### `pokemon_dictionary.py` — 寶可夢圖鑑

- 啟動後自動向 [PokéAPI](https://pokeapi.co/) 抓取**皮卡丘**的基本資料
- 按下 **空白鍵** 即可隨機抓取 1～151 號寶可夢
- 以 `requests` 下載寶可夢官方圖片，透過 `io.BytesIO` 轉換為 `pygame.Surface` 直接渲染
- 同步呼叫（無 Threading），每次按鍵會短暫等待 API 回應

**顯示欄位**：名稱、身高、體重、正面圖示

**使用的 API**：
```
GET https://pokeapi.co/api/v2/pokemon/{id 或 name}
```

| 欄位 | 說明 |
|------|------|
| `name` | 寶可夢英文名稱 |
| `height` | 身高（單位：分米，÷10 = 公尺） |
| `weight` | 體重（單位：百克，÷10 = 公斤） |
| `sprites.front_default` | 正面圖片 URL |

---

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

---

## 專案目標

本專案旨在演示以下核心概念：

1. **同步 vs. 非同步的效能差異** — 透過實際測量 5 支 API 呼叫時間，對比串行與並行的效率
2. **非阻塞 UI 設計** — 展示如何在 Pygame 中使用執行緒避免網路請求凍結畫面
3. **執行緒間共享狀態** — 示範主執行緒與背景執行緒之間的安全資料交換方式

---

## 技術棧

| 技術 | 用途 |
|------|------|
| Python 3.13+ | 執行環境 |
| pygame | 2D 遊戲框架 / UI 渲染 |
| requests | HTTP 客戶端 |
| threading | 並行處理 |

---

## 如何貢獻

歡迎提出 Issue 或 Pull Request！

1. Fork 本專案
2. 建立分支 (`git checkout -b feature/your-feature`)
3. 提交變更 (`git commit -m 'Add some feature'`)
4. 推送分支 (`git push origin feature/your-feature`)
5. 開啟 Pull Request

---

## 授權

MIT License — 自由使用、修改與分發。

---

## 常見問題

### Q: 為什麼不使用 `async/await` 或 `asyncio`？

本專案聚焦於 **Threading** 的基本用法，以便理解多執行緒概念。若要學習 asyncio，可參考 [Python asyncio 官方文檔](https://docs.python.org/3/library/asyncio.html)。

### Q: 在 Windows/Linux 上執行時字型顯示問題？

請修改 `main.py` 中的字型路徑：

```python
font_path = pygame.font.match_font("simhei")  # Windows
# 或
font_path = pygame.font.match_font("wqy-zenhei")  # Linux
```

### Q: 如何顯示多筆 API 資料？

可參考 `async_call_api.py` 的模式，將結果存入列表後依序渲染。

---

## 延伸學習

- [Python threading 文件](https://docs.python.org/3/library/threading.html)
- [Pygame 官方教學](https://www.pygame.org/wiki/tutorials)
- [RESTful API 設計原則](https://restfulapi.net/)
