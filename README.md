# 🚀 AI・數據・金融科技 新聞整理器

自動收集和整理每日科技新聞，專注於 AI、數據科學、金融科技領域。

## ✨ 功能特色

- 📰 **多來源新聞抓取**: 從國內外多個權威科技媒體抓取新聞
- 🎯 **智能過濾**: 自動過濾與 AI、數據、金融科技相關的新聞
- 📊 **分類整理**: 按地區和主題自動分類
- 🎨 **精美報告**: 生成美觀的 HTML 日報，方便閱讀
- 💾 **數據導出**: 支援 JSON 格式導出，便於進一步分析
- ⚡ **快速高效**: 並行抓取，秒級完成

## 📋 新聞來源

### 國際科技媒體
- TechCrunch
- The Verge
- MIT Technology Review
- VentureBeat AI
- AI News

### 台灣科技媒體
- 科技新報
- iThome
- 數位時代

## 🔍 涵蓋主題

### 🤖 AI 人工智慧
- 機器學習、深度學習
- 大型語言模型（LLM）
- ChatGPT、Claude、Gemini 等
- 自然語言處理（NLP）
- 電腦視覺

### 📊 數據 / 大數據
- 數據科學
- 數據分析
- 商業智能（BI）
- 數據工程
- 數據視覺化

### 💰 金融科技
- 區塊鏈技術
- 加密貨幣
- 數位支付
- 數位銀行
- 保險科技、監理科技

## 🚀 快速開始

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 執行程式

```bash
python main.py
```

程式會自動：
1. 從多個來源抓取最新新聞
2. 過濾和分類相關新聞
3. 生成 HTML 報告
4. 在瀏覽器中開啟報告

### 3. 查看報告

報告會儲存在 `output/` 目錄下，格式如：
- `news_report_20241030_143000.html`

## 🛠️ 進階使用

### 指定輸出格式

```bash
# 只生成 HTML（預設）
python main.py --output html

# 只生成 JSON
python main.py --output json

# 同時生成 HTML 和 JSON
python main.py --output both
```

### 自訂輸出檔名

```bash
python main.py --filename my_daily_news
```

### 不自動開啟瀏覽器

```bash
python main.py --no-open
```

### 完整範例

```bash
python main.py --output both --filename tech_news_$(date +%Y%m%d) --no-open
```

## ⚙️ 設定

### 自訂關鍵字

編輯 `config.py` 中的 `KEYWORDS` 字典：

```python
KEYWORDS = {
    "AI": [
        "artificial intelligence", "machine learning", "人工智慧", ...
    ],
    "數據/大數據": [
        "data science", "big data", "數據科學", ...
    ],
    "金融科技": [
        "fintech", "blockchain", "金融科技", ...
    ]
}
```

### 新增新聞來源

編輯 `config.py` 中的 `NEWS_SOURCES` 字典：

```python
NEWS_SOURCES = {
    "國際科技": [
        {
            "name": "Your News Source",
            "url": "https://example.com/rss",
            "language": "en"
        }
    ]
}
```

## 📁 專案結構

```
ClaudeWeb/
├── main.py              # 主程式
├── config.py            # 配置檔（新聞來源、關鍵字）
├── news_fetcher.py      # 新聞抓取模組
├── news_filter.py       # 新聞過濾模組
├── news_formatter.py    # 報告生成模組
├── requirements.txt     # Python 依賴
├── .gitignore          # Git 忽略檔案
├── output/             # 輸出目錄（自動生成）
│   ├── *.html          # HTML 報告
│   └── *.json          # JSON 數據
└── README.md           # 說明文件
```

## 🔧 系統需求

- Python 3.7+
- 網路連線
- 支援的作業系統：Windows、macOS、Linux

## 📦 依賴套件

- `feedparser`: RSS feed 解析
- `requests`: HTTP 請求
- `beautifulsoup4`: HTML 解析
- `python-dateutil`: 日期處理
- `lxml`: XML 解析

## 🎯 使用場景

- 📖 **每日新聞閱讀**: 快速掌握 AI/數據/金融科技領域動態
- 🔍 **趨勢研究**: 追蹤科技趨勢和熱門話題
- 📊 **數據分析**: 導出 JSON 進行新聞數據分析
- 🤖 **自動化**: 結合 cron/排程器實現每日自動執行

## 🔄 定期執行

### Linux/macOS (使用 crontab)

每天早上 8 點自動執行：

```bash
crontab -e
```

加入：
```
0 8 * * * cd /path/to/ClaudeWeb && python main.py --no-open
```

### Windows (使用工作排程器)

1. 開啟「工作排程器」
2. 建立基本工作
3. 設定觸發程序（每日）
4. 設定動作（執行程式）：
   - 程式: `python`
   - 引數: `main.py --no-open`
   - 開始位置: 專案目錄路徑

## 🐛 疑難排解

### 問題：無法抓取新聞

**解決方案**:
1. 檢查網路連線
2. 確認 RSS 來源是否可用
3. 檢查防火牆設定

### 問題：找不到相關新聞

**解決方案**:
1. 檢查 `config.py` 中的關鍵字設定
2. 嘗試增加更多關鍵字
3. 確認新聞來源有相關內容

### 問題：中文顯示亂碼

**解決方案**:
1. 確保系統支援 UTF-8
2. 使用支援 UTF-8 的文字編輯器開啟 HTML

## 📝 授權

MIT License

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📧 聯絡

如有問題或建議，歡迎建立 Issue。

---

**⚡ 立即開始使用，掌握科技脈動！**
