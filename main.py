#!/usr/bin/env python3
"""
AI・數據・金融科技 新聞整理器
每日自動抓取和整理相關科技新聞
"""

import argparse
import sys
from datetime import datetime
from news_fetcher import NewsFetcher
from news_filter import NewsFilter
from news_formatter import NewsFormatter


def print_banner():
    """顯示程式橫幅"""
    banner = """
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║      🚀 AI・數據・金融科技 新聞整理器                    ║
    ║                                                          ║
    ║      自動收集和整理每日科技新聞                          ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """主函數"""
    print_banner()

    # 解析命令列參數
    parser = argparse.ArgumentParser(description='新聞整理器')
    parser.add_argument(
        '--output',
        '-o',
        default='html',
        choices=['html', 'json', 'both'],
        help='輸出格式 (預設: html)'
    )
    parser.add_argument(
        '--filename',
        '-f',
        help='輸出檔案名稱（不含副檔名）'
    )
    parser.add_argument(
        '--no-open',
        action='store_true',
        help='不自動開啟 HTML 報告'
    )
    parser.add_argument(
        '--demo',
        action='store_true',
        help='使用示範資料（測試模式）'
    )

    args = parser.parse_args()

    try:
        # 步驟 1: 抓取新聞
        print("\n" + "="*60)
        print("步驟 1/4: 抓取新聞")
        print("="*60)

        if args.demo:
            # 使用示範資料
            print("\n⚠️  使用示範資料模式")
            from demo_data import get_demo_news
            all_news = get_demo_news()
            for region, news_list in all_news.items():
                print(f"  ✓ {region}: 載入 {len(news_list)} 則示範新聞")
        else:
            # 實際抓取
            fetcher = NewsFetcher()
            all_news = fetcher.fetch_all_news()

        # 統計
        total_fetched = sum(len(news_list) for news_list in all_news.values())
        print(f"\n✓ 總共抓取 {total_fetched} 則新聞")

        if total_fetched == 0:
            print("\n⚠ 警告：沒有抓取到任何新聞，請檢查網路連線")
            return

        # 步驟 2: 過濾和分類
        print("\n" + "="*60)
        print("步驟 2/4: 過濾和分類新聞")
        print("="*60)

        filter_obj = NewsFilter()
        filtered_news = filter_obj.filter_and_classify(all_news)

        # 去重和排序
        for region in filtered_news:
            for category in filtered_news[region]:
                news_list = filtered_news[region][category]
                news_list = filter_obj.remove_duplicates(news_list)
                news_list = filter_obj.sort_by_date(news_list)
                filtered_news[region][category] = news_list

        # 統計
        total_filtered = sum(
            len(news_list)
            for region_data in filtered_news.values()
            for news_list in region_data.values()
        )
        print(f"\n✓ 過濾後剩餘 {total_filtered} 則相關新聞")

        if total_filtered == 0:
            print("\n⚠ 警告：沒有找到符合關鍵字的新聞")
            print("  建議：檢查 config.py 中的關鍵字設定")
            return

        # 步驟 3: 生成報告
        print("\n" + "="*60)
        print("步驟 3/4: 生成報告")
        print("="*60)

        formatter = NewsFormatter()

        output_files = []

        # 生成檔案名稱
        if args.filename:
            base_filename = args.filename
        else:
            base_filename = f"news_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # HTML 輸出
        if args.output in ['html', 'both']:
            html_file = formatter.generate_html_report(
                filtered_news,
                filename=f"{base_filename}.html"
            )
            output_files.append(html_file)
            print(f"✓ HTML 報告已生成: {html_file}")

        # JSON 輸出
        if args.output in ['json', 'both']:
            json_file = formatter.save_json(
                filtered_news,
                filename=f"{base_filename}.json"
            )
            output_files.append(json_file)
            print(f"✓ JSON 資料已儲存: {json_file}")

        # 步驟 4: 完成
        print("\n" + "="*60)
        print("步驟 4/4: 完成")
        print("="*60)

        print(f"\n✅ 新聞整理完成！")
        print(f"📊 總計收集 {total_filtered} 則相關新聞")
        print(f"\n輸出檔案:")
        for file in output_files:
            print(f"  📄 {file}")

        # 自動開啟 HTML（如果有生成且未禁用）
        if args.output in ['html', 'both'] and not args.no_open:
            print(f"\n正在開啟 HTML 報告...")
            open_html(output_files[0])

        print("\n" + "="*60)
        print("感謝使用 AI 新聞整理器！")
        print("="*60 + "\n")

    except KeyboardInterrupt:
        print("\n\n⚠ 使用者中斷執行")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ 錯誤: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def open_html(filepath: str):
    """開啟 HTML 檔案"""
    import os
    import webbrowser
    import platform

    try:
        # 取得絕對路徑
        abs_path = os.path.abspath(filepath)

        # 根據作業系統開啟
        if platform.system() == 'Darwin':  # macOS
            os.system(f'open "{abs_path}"')
        elif platform.system() == 'Windows':
            os.startfile(abs_path)
        else:  # Linux
            webbrowser.open(f'file://{abs_path}')

        print(f"✓ 已在瀏覽器中開啟報告")
    except Exception as e:
        print(f"⚠ 無法自動開啟瀏覽器: {str(e)}")
        print(f"  請手動開啟: {filepath}")


if __name__ == "__main__":
    main()
