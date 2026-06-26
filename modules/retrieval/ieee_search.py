"""
IEEE Xplore 论文检索模块
物联网、电子工程、计算机科学最权威的数据库
"""

import requests
import pandas as pd
from typing import List, Dict


class IEEESearch:
    """IEEE Xplore 搜索类"""

    BASE_URL = "http://ieeexploreapi.ieee.org/api/v1/search/articles"

    def __init__(self, api_key: str = None):
        """
        初始化搜索客户端

        Args:
            api_key: IEEE API密钥（可选，免费注册获取）
        """
        self.api_key = api_key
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
        # 如果没有API密钥，使用网页搜索方式
        if not self.api_key:
            return self._search_web(query, max_results)

        params = {
            "apikey": self.api_key,
            "querytext": query,
            "max_records": max_results,
            "format": "json"
        }

        try:
            response = self.session.get(self.BASE_URL, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()

            results = []
            for article in data.get("articles", []):
                # 提取作者
                authors = []
                for author in article.get("authors", {}).get("author", []):
                    name = f"{author.get('given-name', '')} {author.get('last-name', '')}".strip()
                    if name:
                        authors.append(name)

                # 提取DOI
                doi = article.get("doi", "")

                paper_info = {
                    "title": article.get("title", ""),
                    "authors": authors,
                    "abstract": article.get("abstract", ""),
                    "published": str(article.get("publication_year", "")),
                    "journal": article.get("publication_title", ""),
                    "doi": doi,
                    "url": f"https://doi.org/{doi}" if doi else f"https://ieeexplore.ieee.org/document/{article.get('article_number', '')}",
                    "pdf_url": f"https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&arnumber={article.get('article_number', '')}" if article.get("pdf_url") else "",
                    "citation_count": article.get("citing_paper_count", 0),
                    "ieeeproc": article.get("ieeeproc", ""),
                    "content_type": article.get("content_type", ""),
                    "source": "IEEE Xplore"
                }
                results.append(paper_info)

            return results

        except Exception as e:
            print(f"IEEE Xplore 搜索出错: {e}")
            return []

    def _search_web(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        通过网页搜索（无需API密钥）
        """
        # 使用Google Scholar搜索IEEE论文
        search_query = f"site:ieeexplore.ieee.org {query}"

        try:
            from scholarly import scholarly
            search_results = scholarly.search_pubs(search_query)

            results = []
            for i, paper in enumerate(search_results):
                if i >= max_results:
                    break

                bib = paper.get('bib', {})
                paper_info = {
                    "title": bib.get('title', ''),
                    "authors": bib.get('author', []),
                    "abstract": bib.get('abstract', ''),
                    "published": str(bib.get('pub_year', '')),
                    "venue": bib.get('venue', ''),
                    "url": paper.get('pub_url', ''),
                    "doi": bib.get('doi', ''),
                    "citation_count": paper.get('num_citations', 0),
                    "source": "IEEE Xplore"
                }
                results.append(paper_info)

            return results

        except Exception:
            # 如果scholarly不可用，返回提示
            return [{
                "title": "IEEE Xplore 搜索需要API密钥",
                "authors": [],
                "abstract": "请访问 https://developer.ieee.org/ 免费注册获取API密钥，或直接访问 https://ieeexplore.ieee.org/ 手动搜索",
                "published": "",
                "url": "https://ieeexplore.ieee.org/",
                "source": "IEEE Xplore"
            }]

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
