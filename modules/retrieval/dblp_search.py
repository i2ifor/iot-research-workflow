"""
DBLP 论文检索模块
计算机科学领域文献数据库
"""

import requests
import pandas as pd
from typing import List, Dict


class DBLPSearch:
    """DBLP 搜索类"""

    BASE_URL = "https://dblp.org/search/publ/api"

    def __init__(self):
        """初始化搜索客户端"""
        self.session = requests.Session()

    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        url = self.BASE_URL
        params = {
            "q": query,
            "format": "json",
            "h": max_results
        }

        try:
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()

            results = []
            hits = data.get("result", {}).get("hits", {}).get("hit", [])

            if isinstance(hits, dict):
                hits = [hits]

            for hit in hits:
                info = hit.get("info", {})

                # 提取作者
                authors_data = info.get("authors", {}).get("author", [])
                if isinstance(authors_data, dict):
                    authors_data = [authors_data]
                authors = [a.get("text", a) if isinstance(a, dict) else str(a) for a in authors_data]

                # 提取年份
                year = info.get("year", "")
                if isinstance(year, dict):
                    year = year.get("text", "")

                paper_info = {
                    "title": info.get("title", "").rstrip("."),
                    "authors": authors,
                    "abstract": "",  # DBLP不提供摘要
                    "published": str(year),
                    "venue": info.get("venue", ""),
                    "journal": info.get("journal", ""),
                    "url": info.get("ee", info.get("url", "")),
                    "doi": info.get("doi", ""),
                    "isbn": info.get("isbn", ""),
                    "source": "DBLP"
                }
                results.append(paper_info)

            return results

        except Exception as e:
            print(f"DBLP 搜索出错: {e}")
            return []

    def search_by_venue(self, venue: str, max_results: int = 10) -> List[Dict]:
        """按会议/期刊搜索"""
        return self.search(f"venue:{venue}", max_results)

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
