"""
新聞抓取模組：從多個 RSS 來源抓取新聞
"""

import requests
import xml.etree.ElementTree as ET
from datetime import datetime
from typing import List, Dict
from config import NEWS_SOURCES, FETCH_CONFIG


class NewsFetcher:
    """新聞抓取器"""

    def __init__(self):
        self.timeout = FETCH_CONFIG['timeout']
        self.max_retries = FETCH_CONFIG['max_retries']
        self.user_agent = FETCH_CONFIG['user_agent']

    def fetch_all_news(self) -> Dict[str, List[Dict]]:
        """
        從所有配置的新聞來源抓取新聞

        Returns:
            Dict: {category: [news_items]}
        """
        all_news = {}

        for category, sources in NEWS_SOURCES.items():
            print(f"\n正在抓取 {category} 新聞...")
            category_news = []

            for source in sources:
                try:
                    news_items = self.fetch_from_source(source)
                    category_news.extend(news_items)
                    print(f"  ✓ {source['name']}: 抓取 {len(news_items)} 則新聞")
                except Exception as e:
                    print(f"  ✗ {source['name']}: 抓取失敗 - {str(e)}")

            all_news[category] = category_news

        return all_news

    def fetch_from_source(self, source: Dict) -> List[Dict]:
        """
        從單一來源抓取新聞

        Args:
            source: 新聞來源配置

        Returns:
            List[Dict]: 新聞列表
        """
        # 抓取 RSS feed
        headers = {'User-Agent': self.user_agent}
        response = requests.get(source['url'], headers=headers, timeout=self.timeout)
        response.raise_for_status()

        # 解析 XML
        root = ET.fromstring(response.content)

        news_items = []

        # 嘗試解析 RSS 2.0 格式
        for item in root.findall('.//item'):
            title = self._get_text(item, 'title', '無標題')
            link = self._get_text(item, 'link', '')
            description = self._get_text(item, 'description', '')
            pub_date = self._get_text(item, 'pubDate', '')

            news_item = {
                'title': title,
                'link': link,
                'description': self._clean_description(description),
                'published': self._parse_date(pub_date),
                'source': source['name'],
                'language': source['language']
            }
            news_items.append(news_item)

        # 如果沒有找到 item，嘗試 Atom 格式
        if not news_items:
            # Atom feeds 使用 namespace
            namespaces = {'atom': 'http://www.w3.org/2005/Atom'}
            for entry in root.findall('.//atom:entry', namespaces):
                title = self._get_text_ns(entry, 'atom:title', namespaces, '無標題')

                # Atom 的 link 是屬性
                link_elem = entry.find('atom:link[@rel="alternate"]', namespaces)
                if link_elem is None:
                    link_elem = entry.find('atom:link', namespaces)
                link = link_elem.get('href', '') if link_elem is not None else ''

                content = self._get_text_ns(entry, 'atom:content', namespaces, '')
                if not content:
                    content = self._get_text_ns(entry, 'atom:summary', namespaces, '')

                published = self._get_text_ns(entry, 'atom:published', namespaces, '')
                if not published:
                    published = self._get_text_ns(entry, 'atom:updated', namespaces, '')

                news_item = {
                    'title': title,
                    'link': link,
                    'description': self._clean_description(content),
                    'published': self._parse_date(published),
                    'source': source['name'],
                    'language': source['language']
                }
                news_items.append(news_item)

        return news_items

    def _get_text(self, element, tag: str, default: str = '') -> str:
        """從 XML 元素中取得文字"""
        child = element.find(tag)
        return child.text if child is not None and child.text else default

    def _get_text_ns(self, element, tag: str, namespaces: dict, default: str = '') -> str:
        """從 XML 元素中取得文字（使用 namespace）"""
        child = element.find(tag, namespaces)
        return child.text if child is not None and child.text else default

    def _clean_description(self, description: str) -> str:
        """清理描述文字，移除 HTML 標籤"""
        from bs4 import BeautifulSoup

        if not description:
            return ""

        # 移除 HTML 標籤
        soup = BeautifulSoup(description, 'html.parser')
        text = soup.get_text()

        # 清理多餘的空白
        text = ' '.join(text.split())

        # 限制長度
        if len(text) > 300:
            text = text[:300] + "..."

        return text

    def _parse_date(self, date_string: str) -> datetime:
        """解析日期字串"""
        if not date_string:
            return datetime.now()

        try:
            from dateutil import parser
            return parser.parse(date_string)
        except:
            return datetime.now()


def test_fetcher():
    """測試函數"""
    fetcher = NewsFetcher()
    all_news = fetcher.fetch_all_news()

    print("\n" + "="*50)
    print("抓取結果統計:")
    print("="*50)

    for category, news_list in all_news.items():
        print(f"{category}: {len(news_list)} 則新聞")


if __name__ == "__main__":
    test_fetcher()
