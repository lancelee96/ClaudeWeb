"""
新聞過濾模組：根據關鍵字過濾和分類新聞
"""

from typing import List, Dict
from config import KEYWORDS
import re


class NewsFilter:
    """新聞過濾器"""

    def __init__(self):
        self.keywords = KEYWORDS

    def filter_and_classify(self, all_news: Dict[str, List[Dict]]) -> Dict[str, Dict[str, List[Dict]]]:
        """
        過濾並分類新聞

        Args:
            all_news: {地區category: [news_items]}

        Returns:
            Dict: {地區: {主題category: [filtered_news]}}
        """
        filtered_news = {}

        for region, news_list in all_news.items():
            print(f"\n正在過濾 {region} 新聞...")

            region_classified = {
                "AI": [],
                "數據/大數據": [],
                "金融科技": []
            }

            for news in news_list:
                # 檢查新聞屬於哪些主題
                matched_categories = self._match_categories(news)

                # 將新聞加入對應的分類
                for category in matched_categories:
                    region_classified[category].append(news)

            # 統計
            for category, items in region_classified.items():
                print(f"  {category}: {len(items)} 則相關新聞")

            filtered_news[region] = region_classified

        return filtered_news

    def _match_categories(self, news: Dict) -> List[str]:
        """
        檢查新聞屬於哪些主題分類

        Args:
            news: 新聞項目

        Returns:
            List[str]: 匹配的分類列表
        """
        matched = []

        # 合併標題和描述進行關鍵字匹配
        text = (news['title'] + ' ' + news['description']).lower()

        for category, keywords in self.keywords.items():
            if self._contains_keywords(text, keywords):
                matched.append(category)

        return matched

    def _contains_keywords(self, text: str, keywords: List[str]) -> bool:
        """
        檢查文字是否包含任何關鍵字

        Args:
            text: 要檢查的文字
            keywords: 關鍵字列表

        Returns:
            bool: 是否包含關鍵字
        """
        for keyword in keywords:
            # 使用正則表達式進行單字邊界匹配（英文）
            # 對中文則直接搜尋
            if self._is_chinese(keyword):
                if keyword in text:
                    return True
            else:
                # 英文使用單字邊界匹配，避免部分匹配
                pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
                if re.search(pattern, text):
                    return True

        return False

    def _is_chinese(self, text: str) -> bool:
        """檢查文字是否包含中文字符"""
        return bool(re.search(r'[\u4e00-\u9fff]', text))

    def remove_duplicates(self, news_list: List[Dict]) -> List[Dict]:
        """
        移除重複的新聞（基於標題）

        Args:
            news_list: 新聞列表

        Returns:
            List[Dict]: 去重後的新聞列表
        """
        seen_titles = set()
        unique_news = []

        for news in news_list:
            title_lower = news['title'].lower()
            if title_lower not in seen_titles:
                seen_titles.add(title_lower)
                unique_news.append(news)

        return unique_news

    def sort_by_date(self, news_list: List[Dict], reverse: bool = True) -> List[Dict]:
        """
        按日期排序新聞

        Args:
            news_list: 新聞列表
            reverse: 是否倒序（最新的在前）

        Returns:
            List[Dict]: 排序後的新聞列表
        """
        return sorted(news_list, key=lambda x: x['published'], reverse=reverse)


def test_filter():
    """測試函數"""
    from news_fetcher import NewsFetcher

    # 抓取新聞
    fetcher = NewsFetcher()
    all_news = fetcher.fetch_all_news()

    # 過濾分類
    filter_obj = NewsFilter()
    filtered = filter_obj.filter_and_classify(all_news)

    print("\n" + "="*50)
    print("過濾結果:")
    print("="*50)

    for region, categories in filtered.items():
        print(f"\n{region}:")
        for category, news_list in categories.items():
            print(f"  {category}: {len(news_list)} 則")


if __name__ == "__main__":
    test_filter()
