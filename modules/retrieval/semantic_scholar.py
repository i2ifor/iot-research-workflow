"""
Semantic Scholar 论文检索模块
AI驱动的学术搜索引擎，国内可访问
"""

import requests
import pandas as pd
import time
from typing import List, Dict, Optional


class SemanticScholarSearch:
    """Semantic Scholar 搜索类"""

    BASE_URL = "https://api.semanticscholar.org/graph/v1"

    def __init__(self):
        """初始化搜索客户端"""
        self.session = requests.Session()
        self.last_request_time = 0
        self.min_interval = 3  # 最小请求间隔（秒）

    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        # 限制请求频率
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)

        url = f"{self.BASE_URL}/paper/search"
        params = {
            'query': query,
            'limit': max_results,
            'fields': 'title,authors,abstract,year,citationCount,url,openAccessPdf,externalIds,venue,publicationDate'
        }

        for attempt in range(2):  # 最多重试2次
            try:
                response = self.session.get(url, params=params, timeout=20)
                self.last_request_time = time.time()

                if response.status_code == 429:
                    if attempt == 0:
                        # 等待后重试
                        time.sleep(5)
                        continue
                    else:
                        return [{'title': '⚠️ 请求过于频繁', 'authors': [], 'summary': 'Semantic Scholar API请求限制，请稍后重试', 'source': 'Semantic Scholar'}]

                response.raise_for_status()
                data = response.json()

                results = []
                for paper in data.get('data', []):
                    # 提取作者
                    authors = [a.get('name', '') for a in paper.get('authors', [])]

                    # 提取PDF链接
                    pdf_url = ''
                    if paper.get('openAccessPdf'):
                        pdf_url = paper['openAccessPdf'].get('url', '')

                    # 提取外部ID
                    external_ids = paper.get('externalIds', {})
                    arxiv_id = external_ids.get('ArXiv', '')
                    doi = external_ids.get('DOI', '')

                    paper_info = {
                        'title': paper.get('title', ''),
                        'authors': authors,
                        'summary': paper.get('abstract', '') or '',
                        'published': paper.get('publicationDate', '') or str(paper.get('year', '')),
                        'pdf_url': pdf_url,
                        'abs_url': paper.get('url', ''),
                        'citation_count': paper.get('citationCount', 0),
                        'venue': paper.get('venue', ''),
                        'doi': doi,
                        'arxiv_id': arxiv_id,
                        'source': 'Semantic Scholar'
                    }
                    results.append(paper_info)

                return results

            except requests.exceptions.HTTPError as e:
                if e.response and e.response.status_code == 429:
                    if attempt == 0:
                        time.sleep(5)
                        continue
                    return [{'title': '⚠️ 请求过于频繁', 'authors': [], 'summary': 'Semantic Scholar API请求限制，请稍后重试', 'source': 'Semantic Scholar'}]
                print(f"Semantic Scholar搜索出错: {e}")
                return [{'title': '⚠️ Semantic Scholar搜索出错', 'authors': [], 'summary': f'错误: {str(e)}', 'source': 'Semantic Scholar'}]
            except Exception as e:
                print(f"Semantic Scholar搜索出错: {e}")
                return [{'title': '⚠️ Semantic Scholar搜索出错', 'authors': [], 'summary': f'错误: {str(e)}', 'source': 'Semantic Scholar'}]

        return []

    def search_by_arxiv(self, arxiv_id: str) -> Optional[Dict]:
        """通过arXiv ID搜索"""
        url = f"{self.BASE_URL}/paper/ARXIV:{arxiv_id}"
        params = {'fields': 'title,authors,abstract,year,citationCount,url,openAccessPdf'}

        try:
            response = self.session.get(url, params=params, timeout=15)
            response.raise_for_status()
            paper = response.json()

            authors = [a.get('name', '') for a in paper.get('authors', [])]
            pdf_url = paper.get('openAccessPdf', {}).get('url', '') if paper.get('openAccessPdf') else ''

            return {
                'title': paper.get('title', ''),
                'authors': authors,
                'summary': paper.get('abstract', ''),
                'published': str(paper.get('year', '')),
                'pdf_url': pdf_url,
                'abs_url': paper.get('url', ''),
                'citation_count': paper.get('citationCount', 0),
                'source': 'Semantic Scholar'
            }
        except Exception as e:
            print(f"获取论文详情出错: {e}")
            return None

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
