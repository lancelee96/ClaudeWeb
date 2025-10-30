"""
配置檔：新聞來源和關鍵字設定
"""

# 新聞來源 RSS feeds
NEWS_SOURCES = {
    "國際科技": [
        {
            "name": "Hacker News",
            "url": "https://hnrss.org/frontpage",
            "language": "en"
        },
        {
            "name": "ArXiv CS.AI",
            "url": "https://rss.arxiv.org/rss/cs.AI",
            "language": "en"
        },
        {
            "name": "Google AI Blog",
            "url": "https://blog.research.google/feeds/posts/default",
            "language": "en"
        },
        {
            "name": "OpenAI Blog",
            "url": "https://openai.com/blog/rss.xml",
            "language": "en"
        },
        {
            "name": "MIT News AI",
            "url": "https://news.mit.edu/topic/mitartificial-intelligence2-rss.xml",
            "language": "en"
        }
    ],
    "台灣科技": [
        {
            "name": "科技新報",
            "url": "https://feeds.feedburner.com/technews",
            "language": "zh-TW"
        },
        {
            "name": "iThome",
            "url": "https://www.ithome.com.tw/rss",
            "language": "zh-TW"
        },
        {
            "name": "數位時代",
            "url": "https://www.bnext.com.tw/rss",
            "language": "zh-TW"
        }
    ]
}

# 關鍵字設定（用於過濾相關新聞）
KEYWORDS = {
    "AI": [
        # 英文
        "artificial intelligence", "ai", "machine learning", "deep learning",
        "neural network", "chatgpt", "gpt", "llm", "large language model",
        "generative ai", "openai", "anthropic", "claude", "gemini",
        "transformer", "nlp", "natural language processing", "computer vision",
        # 中文
        "人工智慧", "人工智能", "機器學習", "深度學習", "神經網路",
        "生成式AI", "大型語言模型", "語言模型", "自然語言處理"
    ],
    "數據/大數據": [
        # 英文
        "data", "big data", "data science", "data analytics", "data engineering",
        "database", "data warehouse", "etl", "business intelligence", "bi",
        "data visualization", "analytics", "hadoop", "spark",
        # 中文
        "數據", "資料", "大數據", "數據科學", "資料科學", "數據分析",
        "商業智能", "數據視覺化", "資料視覺化"
    ],
    "金融科技": [
        # 英文
        "fintech", "financial technology", "blockchain", "cryptocurrency",
        "bitcoin", "ethereum", "defi", "decentralized finance", "nft",
        "digital payment", "mobile payment", "payment", "digital banking",
        "insurtech", "regtech", "wealthtech", "robo-advisor",
        # 中文
        "金融科技", "區塊鏈", "加密貨幣", "比特幣", "以太坊",
        "去中心化金融", "數位支付", "行動支付", "數位銀行",
        "保險科技", "監理科技", "理財科技", "機器人理財"
    ]
}

# 輸出設定
OUTPUT_CONFIG = {
    "output_dir": "output",
    "html_template": "news_template.html",
    "max_news_per_category": 20,
    "date_format": "%Y-%m-%d %H:%M"
}

# 抓取設定
FETCH_CONFIG = {
    "timeout": 15,  # 秒
    "max_retries": 3,
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
