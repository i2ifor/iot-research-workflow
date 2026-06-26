"""
Bing Scholar 论文检索模块
通过Bing搜索学术论文（Google Scholar的替代方案）
"""

import urllib.request
import urllib.parse
import ssl
import re
import pandas as pd
from typing import List, Dict


class BingScholarSearch:
    """Bing Scholar 搜索类"""

    BASE_URL = "https://www.bing.com/search"

    def __init__(self):
        """初始化搜索客户端"""
        self.ssl_context = ssl.create_default_context()
        self.ssl_context.check_hostname = False
        self.ssl_context.verify_mode = ssl.CERT_NONE

    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        # 添加学术搜索关键词
        academic_query = f"{query} filetype:pdf OR site:arxiv.org OR site:ieee.org OR site:acm.org"

        params = {
            'q': academic_query,
            'count': max_results
        }

        url = f"{self.BASE_URL}?{urllib.parse.urlencode(params)}"

        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            response = urllib.request.urlopen(req, timeout=30, context=self.ssl_context)
            html = response.read().decode('utf-8')

            # 简单解析搜索结果
            results = []

            # 提取标题和链接
            title_pattern = r'<h2><a[^>]*href="([^"]*)"[^>]*>(.*?)</a></h2>'
            matches = re.findall(title_pattern, html, re.DOTALL)

            for url_match, title_match in matches[:max_results]:
                # 清理HTML标签
                title = re.sub(r'<[^>]+>', '', title_match).strip()

                if title and url_match.startswith('http'):
                    paper_info = {
                        'title': title,
                        'authors': [],
                        'abstract': '',
                        'published': '',
                        'url': url_match,
                        'pdf_url': url_match if '.pdf' in url_match else '',
                        'source': 'Bing Scholar'
                    }
                    results.append(paper_info)

            return results

        except Exception as e:
            print(f"Bing Scholar搜索出错: {e}")
            return []

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """转换为DataFrame"""
        return pd.DataFrame(results)
