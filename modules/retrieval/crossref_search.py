"""
Crossref 论文检索模块
学术DOI搜索，覆盖多学科
"""

import requests
import pandas as pd
from typing import List, Dict


class CrossrefSearch:
    """Crossref 搜索类"""

    BASE_URL = "https://api.crossref.org/works"

    def __init__(self, email: str = None):
        """
        初始化搜索客户端

        Args:
            email: 邮箱（可选，提高API优先级）
        """
        self.session = requests.Session()
        self.email = email
        if email:
            self.session.headers.update({"User-Agent": f"ResearchWorkflow/1.0 (mailto:{email})"})

    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        params = {
            "query": query,
            "rows": max_results,
            "select": "DOI,title,author,abstract,published-print,publisher,container-title,URL,link"
        }

        try:
            response = self.session.get(self.BASE_URL, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()

            results = []
            for item in data.get("message", {}).get("items", []):
                # 提取标题
                title_list = item.get("title", [])
                title = title_list[0] if title_list else ""

                # 提取作者
                authors = []
                for author in item.get("author", []):
                    name = f"{author.get('given', '')} {author.get('family', '')}".strip()
                    if name:
                        authors.append(name)

                # 提取摘要
                abstract = item.get("abstract", "")
                # 移除HTML标签
                if abstract:
                    import re
                    abstract = re.sub(r'<[^>]+>', '', abstract)

                # 提取日期
                pub_date = item.get("published-print", {})
                date_parts = pub_date.get("date-parts", [[]])
                year = date_parts[0][0] if date_parts and date_parts[0] else ""

                # 提取期刊
                container = item.get("container-title", [])
                journal = container[0] if container else ""

                # 提取PDF链接
                pdf_url = ""
                for link in item.get("link", []):
                    if "pdf" in link.get("content-type", ""):
                        pdf_url = link.get("URL", "")
                        break

                paper_info = {
                    "title": title.rstrip("."),
                    "authors": authors,
                    "abstract": abstract,
                    "published": str(year),
                    "journal": journal,
                    "publisher": item.get("publisher", ""),
                    "doi": item.get("DOI", ""),
                    "url": item.get("URL", ""),
                    "pdf_url": pdf_url,
                    "citation_count": item.get("is-referenced-by-count", 0),
                    "source": "Crossref"
                }
                results.append(paper_info)

            return results

        except Exception as e:
            print(f"Crossref 搜索出错: {e}")
            return []

    def search_by_doi(self, doi: str) -> Dict:
        """通过DOI搜索"""
        url = f"{self.BASE_URL}/{doi}"
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            data = response.json()
            item = data.get("message", {})
            title_list = item.get("title", [])
            return {
                "title": title_list[0] if title_list else "",
                "doi": doi,
                "url": f"https://doi.org/{doi}"
            }
        except Exception as e:
            print(f"DOI查询出错: {e}")
            return {}

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
