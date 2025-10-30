"""
新聞格式化模組：將新聞輸出為 HTML 或其他格式
"""

import os
import json
from datetime import datetime
from typing import Dict, List
from config import OUTPUT_CONFIG


class NewsFormatter:
    """新聞格式化器"""

    def __init__(self):
        self.output_dir = OUTPUT_CONFIG['output_dir']
        self._ensure_output_dir()

    def _ensure_output_dir(self):
        """確保輸出目錄存在"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_html_report(self, filtered_news: Dict[str, Dict[str, List[Dict]]], filename: str = None) -> str:
        """
        生成 HTML 格式的新聞報告

        Args:
            filtered_news: {地區: {主題: [news]}}
            filename: 輸出檔案名稱

        Returns:
            str: 輸出檔案路徑
        """
        if filename is None:
            filename = f"news_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

        filepath = os.path.join(self.output_dir, filename)

        html_content = self._build_html(filtered_news)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)

        return filepath

    def _build_html(self, filtered_news: Dict[str, Dict[str, List[Dict]]]) -> str:
        """建立 HTML 內容"""

        # 統計總新聞數
        total_count = sum(
            len(news_list)
            for region_data in filtered_news.values()
            for news_list in region_data.values()
        )

        html = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>科技新聞日報 - {datetime.now().strftime('%Y年%m月%d日')}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }}

        .header .date {{
            font-size: 1.2em;
            opacity: 0.9;
        }}

        .header .stats {{
            margin-top: 20px;
            font-size: 1.1em;
            opacity: 0.9;
        }}

        .content {{
            padding: 40px;
        }}

        .region {{
            margin-bottom: 50px;
        }}

        .region-title {{
            font-size: 2em;
            color: #667eea;
            margin-bottom: 30px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}

        .category {{
            margin-bottom: 40px;
        }}

        .category-title {{
            font-size: 1.5em;
            color: #764ba2;
            margin-bottom: 20px;
            padding-left: 15px;
            border-left: 5px solid #764ba2;
        }}

        .news-item {{
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            transition: all 0.3s ease;
            border-left: 4px solid #667eea;
        }}

        .news-item:hover {{
            transform: translateX(5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}

        .news-title {{
            font-size: 1.2em;
            font-weight: bold;
            margin-bottom: 10px;
        }}

        .news-title a {{
            color: #333;
            text-decoration: none;
            transition: color 0.3s;
        }}

        .news-title a:hover {{
            color: #667eea;
        }}

        .news-meta {{
            font-size: 0.9em;
            color: #666;
            margin-bottom: 10px;
        }}

        .news-source {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.85em;
            margin-right: 10px;
        }}

        .news-date {{
            color: #999;
        }}

        .news-description {{
            color: #555;
            line-height: 1.8;
        }}

        .no-news {{
            color: #999;
            font-style: italic;
            padding: 20px;
            text-align: center;
        }}

        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #ddd;
        }}

        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 1.8em;
            }}

            .content {{
                padding: 20px;
            }}

            .region-title {{
                font-size: 1.5em;
            }}

            .category-title {{
                font-size: 1.2em;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 AI・數據・金融科技 新聞日報</h1>
            <div class="date">{datetime.now().strftime('%Y年%m月%d日 %H:%M')}</div>
            <div class="stats">📊 今日收集 {total_count} 則相關新聞</div>
        </div>

        <div class="content">
"""

        # 生成各地區和主題的新聞
        for region, categories in filtered_news.items():
            html += f'            <div class="region">\n'
            html += f'                <h2 class="region-title">🌍 {region}</h2>\n'

            for category, news_list in categories.items():
                html += f'                <div class="category">\n'
                html += f'                    <h3 class="category-title">{self._get_category_icon(category)} {category}</h3>\n'

                if news_list:
                    # 按日期排序並限制數量
                    sorted_news = sorted(news_list, key=lambda x: x['published'], reverse=True)
                    max_news = OUTPUT_CONFIG.get('max_news_per_category', 20)
                    sorted_news = sorted_news[:max_news]

                    for news in sorted_news:
                        html += self._format_news_item(news)
                else:
                    html += '                    <div class="no-news">暫無相關新聞</div>\n'

                html += '                </div>\n'

            html += '            </div>\n'

        html += f"""
        </div>

        <div class="footer">
            <p>由 AI 新聞整理器自動生成 | 資料來源：多個科技新聞網站</p>
            <p>⚡ 本報告每日更新 | 關注 AI、數據科學、金融科技領域最新動態</p>
        </div>
    </div>
</body>
</html>
"""

        return html

    def _format_news_item(self, news: Dict) -> str:
        """格式化單則新聞"""
        title = news['title']
        link = news['link']
        description = news['description']
        source = news['source']
        published = news['published'].strftime('%Y-%m-%d %H:%M')

        return f"""                    <div class="news-item">
                        <div class="news-title">
                            <a href="{link}" target="_blank">{title}</a>
                        </div>
                        <div class="news-meta">
                            <span class="news-source">{source}</span>
                            <span class="news-date">{published}</span>
                        </div>
                        <div class="news-description">{description}</div>
                    </div>
"""

    def _get_category_icon(self, category: str) -> str:
        """取得分類圖示"""
        icons = {
            "AI": "🤖",
            "數據/大數據": "📊",
            "金融科技": "💰"
        }
        return icons.get(category, "📰")

    def save_json(self, filtered_news: Dict, filename: str = None) -> str:
        """
        儲存為 JSON 格式

        Args:
            filtered_news: 過濾後的新聞
            filename: 檔案名稱

        Returns:
            str: 輸出檔案路徑
        """
        if filename is None:
            filename = f"news_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        filepath = os.path.join(self.output_dir, filename)

        # 轉換 datetime 為字串
        json_data = self._convert_for_json(filtered_news)

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)

        return filepath

    def _convert_for_json(self, data):
        """轉換資料以便 JSON 序列化"""
        if isinstance(data, dict):
            return {k: self._convert_for_json(v) for k, v in data.items()}
        elif isinstance(data, list):
            return [self._convert_for_json(item) for item in data]
        elif isinstance(data, datetime):
            return data.isoformat()
        else:
            return data


if __name__ == "__main__":
    # 測試用
    print("此模組需要配合 main.py 使用")
