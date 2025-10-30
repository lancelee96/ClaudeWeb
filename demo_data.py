"""
示範資料模組：用於測試的模擬新聞資料
"""

from datetime import datetime, timedelta

def get_demo_news():
    """取得示範用的新聞資料"""

    now = datetime.now()

    return {
        "國際科技": [
            {
                "title": "OpenAI Releases GPT-5: The Next Generation of Language Models",
                "link": "https://example.com/gpt5-release",
                "description": "OpenAI has announced the release of GPT-5, featuring significant improvements in reasoning capabilities, multi-modal understanding, and reduced hallucinations. The new model shows remarkable performance across various benchmarks.",
                "published": now - timedelta(hours=2),
                "source": "OpenAI Blog",
                "language": "en"
            },
            {
                "title": "Google Unveils Gemini Ultra 2.0 with Enhanced Reasoning",
                "link": "https://example.com/gemini-ultra-2",
                "description": "Google's latest AI model demonstrates breakthrough performance in mathematical reasoning and code generation. Gemini Ultra 2.0 sets new standards in AI capabilities.",
                "published": now - timedelta(hours=5),
                "source": "Google AI Blog",
                "language": "en"
            },
            {
                "title": "Meta's LLaMA 4 Achieves State-of-the-Art Performance",
                "link": "https://example.com/llama4",
                "description": "Meta AI releases LLaMA 4, an open-source large language model that matches proprietary models in performance while maintaining accessibility for researchers and developers worldwide.",
                "published": now - timedelta(hours=8),
                "source": "Meta AI",
                "language": "en"
            },
            {
                "title": "Stanford Researchers Develop New Technique for AI Interpretability",
                "link": "https://example.com/ai-interpretability",
                "description": "A breakthrough method allows researchers to understand how neural networks make decisions, potentially leading to more trustworthy AI systems in critical applications.",
                "published": now - timedelta(hours=12),
                "source": "ArXiv CS.AI",
                "language": "en"
            },
            {
                "title": "Major Banks Adopt Blockchain for Cross-Border Payments",
                "link": "https://example.com/blockchain-banks",
                "description": "Leading financial institutions announce consortium to implement blockchain technology for faster and cheaper international money transfers, marking a significant shift in fintech infrastructure.",
                "published": now - timedelta(hours=15),
                "source": "FinTech News",
                "language": "en"
            },
            {
                "title": "Big Data Analytics Platform Reaches $10B Valuation",
                "link": "https://example.com/bigdata-unicorn",
                "description": "Data analytics startup achieves unicorn status with innovative machine learning platform that helps enterprises extract insights from massive datasets in real-time.",
                "published": now - timedelta(hours=18),
                "source": "TechCrunch",
                "language": "en"
            },
            {
                "title": "Ethereum 3.0 Upgrade Promises 100x Faster Transactions",
                "link": "https://example.com/eth3",
                "description": "The Ethereum blockchain prepares for its most significant upgrade, introducing revolutionary consensus mechanisms and dramatically improved scalability for decentralized applications.",
                "published": now - timedelta(hours=20),
                "source": "CryptoNews",
                "language": "en"
            },
            {
                "title": "AI-Powered Fraud Detection Prevents $500M in Losses",
                "link": "https://example.com/ai-fraud-detection",
                "description": "Financial institutions report massive savings using advanced machine learning algorithms to identify and prevent fraudulent transactions in real-time across global payment networks.",
                "published": now - timedelta(hours=24),
                "source": "Financial Times Tech",
                "language": "en"
            },
            {
                "title": "Deep Learning Model Predicts Stock Market Trends with 85% Accuracy",
                "link": "https://example.com/ai-trading",
                "description": "Researchers demonstrate neural network system that analyzes market data and sentiment to forecast short-term price movements, raising questions about AI's role in financial markets.",
                "published": now - timedelta(hours=28),
                "source": "AI Weekly",
                "language": "en"
            },
            {
                "title": "Digital Banking Platform Reaches 50M Users Milestone",
                "link": "https://example.com/digital-bank-50m",
                "description": "Mobile-first bank celebrates explosive growth as consumers embrace digital-only financial services, challenging traditional banking models with innovative features and lower fees.",
                "published": now - timedelta(hours=30),
                "source": "FinTech Magazine",
                "language": "en"
            }
        ],
        "台灣科技": [
            {
                "title": "台灣 AI 新創獲得 5000 萬美元 B 輪融資",
                "link": "https://example.com/tw-ai-funding",
                "description": "本土人工智慧新創公司宣布完成 B 輪募資，將用於擴展東南亞市場及研發新一代 AI 晶片，展現台灣在全球 AI 產業的競爭力。",
                "published": now - timedelta(hours=3),
                "source": "科技新報",
                "language": "zh-TW"
            },
            {
                "title": "金管會推動開放銀行 3.0，加速金融科技創新",
                "link": "https://example.com/open-banking-tw",
                "description": "金融監督管理委員會公布開放銀行第三階段計畫，將開放更多金融服務 API，促進金融科技業者與銀行合作，提升消費者體驗。",
                "published": now - timedelta(hours=6),
                "source": "iThome",
                "language": "zh-TW"
            },
            {
                "title": "台灣大數據公司協助企業數位轉型，年營收成長 200%",
                "link": "https://example.com/bigdata-growth",
                "description": "專注於企業數據分析的本土公司報告驚人成長，其AI驅動的商業智能平台幫助眾多傳統產業成功實現數位化轉型。",
                "published": now - timedelta(hours=10),
                "source": "數位時代",
                "language": "zh-TW"
            },
            {
                "title": "台北金融科技展登場，展示區塊鏈與 AI 最新應用",
                "link": "https://example.com/fintech-expo",
                "description": "年度金融科技盛會匯集產官學界，聚焦區塊鏈、人工智慧、數位支付等領域，探討金融服務的未來發展趨勢。",
                "published": now - timedelta(hours=14),
                "source": "科技新報",
                "language": "zh-TW"
            },
            {
                "title": "國內首家純網銀用戶突破 300 萬，數位金融普及加速",
                "link": "https://example.com/digital-bank-3m",
                "description": "台灣純網路銀行宣布用戶數達到新里程碑，其創新的金融服務和優惠利率吸引年輕族群，推動台灣金融科技發展。",
                "published": now - timedelta(hours=18),
                "source": "iThome",
                "language": "zh-TW"
            },
            {
                "title": "台灣 AI 研究團隊在國際機器學習競賽奪冠",
                "link": "https://example.com/ai-competition-win",
                "description": "來自台灣的研究團隊在頂尖機器學習競賽中脫穎而出，其創新演算法在圖像識別和自然語言處理任務上表現卓越。",
                "published": now - timedelta(hours=22),
                "source": "科技新報",
                "language": "zh-TW"
            },
            {
                "title": "央行數位貨幣試行計畫進入第二階段",
                "link": "https://example.com/cbdc-phase2",
                "description": "中央銀行宣布數位新台幣試點計畫擴大規模，更多金融機構和零售商加入測試，為未來正式推出做準備。",
                "published": now - timedelta(hours=26),
                "source": "數位時代",
                "language": "zh-TW"
            },
            {
                "title": "台灣資料科學社群年會吸引上千人參與",
                "link": "https://example.com/datasci-conf",
                "description": "資料科學與大數據領域專家齊聚一堂，分享最新技術趨勢、產業應用案例，以及 AI 倫理等重要議題。",
                "published": now - timedelta(hours=30),
                "source": "iThome",
                "language": "zh-TW"
            }
        ]
    }


if __name__ == "__main__":
    # 測試
    news = get_demo_news()
    for region, items in news.items():
        print(f"\n{region}: {len(items)} 則新聞")
