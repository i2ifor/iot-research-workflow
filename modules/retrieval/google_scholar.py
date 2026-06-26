"""
Google Scholar 论文检索模块
通过 scholarly 库搜索 Google Scholar
"""

from typing import List, Dict
import pandas as pd


class GoogleScholarSearch:
    """Google Scholar 搜索类"""

    def __init__(self, proxy: str = None):
        """
        初始化搜索客户端

        Args:
            proxy: 代理地址（可选），格式：http://host:port
        """
        self.proxy = proxy
        try:
            from scholarly import scholarly
            self.scholarly = scholarly

            # 配置代理
            if proxy:
                scholarly.set_proxy(proxy)

            self.available = True
        except ImportError:
            self.available = False
            print("scholarly 库未安装，请运行: pip install scholarly")

    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        if not self.available:
            return [{'title': 'Google Scholar 不可用', 'authors': [],
                    'abstract': '请安装 scholarly 库: pip install scholarly',
                    'published': '', 'source': 'Google Scholar'}]

        results = []

        try:
            # 设置超时和重试
            search_query = self.scholarly.search_pubs(query)

            for i, paper in enumerate(search_query):
                if i >= max_results:
                    break

                bib = paper.get('bib', {})

                # 获取PDF链接
                pdf_url = paper.get('eprint_url', '')
                if not pdf_url and paper.get('open_access', {}).get('oa_url'):
                    pdf_url = paper['open_access']['oa_url']

                paper_info = {
                    'title': bib.get('title', ''),
                    'authors': bib.get('author', []),
                    'abstract': bib.get('abstract', ''),
                    'published': str(bib.get('pub_year', '')),
                    'venue': bib.get('venue', ''),
                    'journal': bib.get('journal', ''),
                    'citation_count': paper.get('num_citations', 0),
                    'url': paper.get('pub_url', paper.get('eprint_url', '')),
                    'pdf_url': pdf_url,
                    'doi': bib.get('doi', ''),
                    'source': 'Google Scholar'
                }
                results.append(paper_info)

        except StopIteration:
            # 搜索结果为空
            pass
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg or "Too Many Requests" in error_msg:
                return [{'title': 'Google Scholar 请求过于频繁', 'authors': [],
                        'abstract': '请稍后再试，或使用其他数据源（如 Semantic Scholar）',
                        'published': '', 'source': 'Google Scholar'}]
            elif "Timeout" in error_msg or "timeout" in error_msg:
                return [{'title': 'Google Scholar 连接超时', 'authors': [],
                        'abstract': '请检查网络连接，或使用代理',
                        'published': '', 'source': 'Google Scholar'}]
            else:
                return [{'title': f'搜索出错: {error_msg[:100]}', 'authors': [],
                        'abstract': '请尝试其他关键词或数据源',
                        'published': '', 'source': 'Google Scholar'}]

        return results

    def search_by_author(self, author: str, max_results: int = 10) -> List[Dict]:
        """
        按作者搜索

        Args:
            author: 作者姓名
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        if not self.available:
            return []

        results = []

        try:
            search_query = self.scholarly.search_author(author)

            for i, author_info in enumerate(search_query):
                if i >= 1:  # 只取第一个作者
                    break

                # 获取作者的论文
                author_filled = self.scholarly.fill(author_info)
                publications = author_filled.get('publications', [])

                for j, pub in enumerate(publications):
                    if j >= max_results:
                        break

                    bib = pub.get('bib', {})
                    paper_info = {
                        'title': bib.get('title', ''),
                        'authors': bib.get('author', [author]),
                        'abstract': bib.get('abstract', ''),
                        'published': str(bib.get('pub_year', '')),
                        'venue': bib.get('venue', ''),
                        'citation_count': pub.get('num_citations', 0),
                        'source': 'Google Scholar'
                    }
                    results.append(paper_info)

        except Exception as e:
            print(f"Google Scholar 作者搜索出错: {e}")
            return []

        return results

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
