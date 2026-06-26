"""
arXiv论文检索模块
用于从arXiv数据库检索学术论文
"""

import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import ssl
import pandas as pd
from typing import List, Dict, Optional


class ArxivSearch:
    """arXiv论文搜索类"""

    BASE_URL = "http://export.arxiv.org/api/query"

    def __init__(self):
        """初始化搜索客户端"""
        # 创建不验证SSL的上下文
        self.ssl_context = ssl.create_default_context()
        self.ssl_context.check_hostname = False
        self.ssl_context.verify_mode = ssl.CERT_NONE

    def search(self, query: str, max_results: int = 10, sort_by: str = 'relevance') -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数
            sort_by: 排序方式 ('relevance', 'lastUpdatedDate', 'submittedDate')

        Returns:
            论文信息列表
        """
        # 映射排序方式
        sort_map = {
            'relevance': 'relevance',
            'lastUpdatedDate': 'lastUpdatedDate',
            'submittedDate': 'submittedDate'
        }

        params = {
            'search_query': f'all:{query}',
            'start': 0,
            'max_results': max_results,
            'sortBy': sort_map.get(sort_by, 'relevance'),
            'sortOrder': 'descending'
        }

        # 构建URL
        url = f"{self.BASE_URL}?{urllib.parse.urlencode(params)}"

        try:
            # 发送请求
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            response = urllib.request.urlopen(req, timeout=15, context=self.ssl_context)
            data = response.read().decode('utf-8')

            # 解析XML
            root = ET.fromstring(data)
            namespace = {'atom': 'http://www.w3.org/2005/Atom'}

            results = []
            for entry in root.findall('atom:entry', namespace):
                # 提取标题
                title = entry.find('atom:title', namespace)
                title_text = title.text.strip().replace('\n', ' ') if title is not None else ''

                # 提取作者
                authors = []
                for author in entry.findall('atom:author', namespace):
                    name = author.find('atom:name', namespace)
                    if name is not None:
                        authors.append(name.text.strip())

                # 提取摘要
                summary = entry.find('atom:summary', namespace)
                summary_text = summary.text.strip().replace('\n', ' ') if summary is not None else ''

                # 提取链接
                pdf_url = ''
                abs_url = ''
                for link in entry.findall('atom:link', namespace):
                    if link.get('title') == 'pdf':
                        pdf_url = link.get('href', '')
                    elif link.get('type') == 'text/html':
                        abs_url = link.get('href', '')

                # 提取发布日期
                published = entry.find('atom:published', namespace)
                pub_date = published.text[:10] if published is not None else ''

                # 提取更新日期
                updated = entry.find('atom:updated', namespace)
                upd_date = updated.text[:10] if updated is not None else ''

                # 提取分类
                categories = []
                for category in entry.findall('atom:category', namespace):
                    term = category.get('term', '')
                    if term:
                        categories.append(term)

                paper_info = {
                    'title': title_text,
                    'authors': authors,
                    'summary': summary_text,
                    'published': pub_date,
                    'updated': upd_date,
                    'pdf_url': pdf_url,
                    'abs_url': abs_url,
                    'categories': categories,
                    'primary_category': categories[0] if categories else '',
                    'source': 'arXiv'
                }
                results.append(paper_info)

            return results

        except Exception as e:
            error_msg = str(e)
            if 'timed out' in error_msg or 'timeout' in error_msg:
                print("arXiv搜索超时: 网络连接问题，arXiv在国内可能被限制")
                return [{'title': '⚠️ arXiv连接超时', 'authors': [], 'summary': 'arXiv API在国内网络环境下可能无法访问。建议：\n1. 使用VPN或代理\n2. 改用DBLP或Crossref数据源\n3. 使用Semantic Scholar数据源', 'source': 'arXiv'}]
            else:
                print(f"arXiv搜索出错: {e}")
                return [{'title': f'⚠️ arXiv搜索出错', 'authors': [], 'summary': f'错误信息: {error_msg}', 'source': 'arXiv'}]

    def search_by_author(self, author: str, max_results: int = 10) -> List[Dict]:
        """按作者搜索"""
        query = f"au:{author}"
        return self.search(query, max_results)

    def search_by_category(self, category: str, max_results: int = 10) -> List[Dict]:
        """按分类搜索"""
        query = f"cat:{category}"
        return self.search(query, max_results)

    def search_recent(self, category: str, days: int = 7, max_results: int = 10) -> List[Dict]:
        """搜索最近发布的论文"""
        query = f"cat:{category}"
        results = self.search(query, max_results, sort_by='submittedDate')

        from datetime import datetime, timedelta
        cutoff_date = datetime.now() - timedelta(days=days)

        filtered_results = []
        for paper in results:
            try:
                pub_date = datetime.strptime(paper['published'][:10], '%Y-%m-%d')
                if pub_date >= cutoff_date:
                    filtered_results.append(paper)
            except:
                filtered_results.append(paper)

        return filtered_results

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
