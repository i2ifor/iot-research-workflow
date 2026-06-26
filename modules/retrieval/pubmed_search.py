"""
PubMed论文检索模块
用于从PubMed数据库检索生物医学论文
"""

import requests
import xml.etree.ElementTree as ET
import pandas as pd
from typing import List, Dict, Optional
from datetime import datetime


class PubMedSearch:
    """PubMed论文搜索类"""

    BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

    def __init__(self, email: str = None):
        """
        初始化搜索客户端

        Args:
            email: 用于NCBI API的邮箱（可选，但建议提供以避免限流）
        """
        self.email = email

    def search(self, query: str, max_results: int = 10, sort: str = 'relevance') -> List[Dict]:
        """
        搜索论文

        Args:
            query: 搜索关键词
            max_results: 最大返回结果数
            sort: 排序方式 ('relevance', 'pub_date', 'first_author')

        Returns:
            论文信息列表
        """
        # 第一步：获取论文ID列表
        search_url = f"{self.BASE_URL}/esearch.fcgi"
        params = {
            'db': 'pubmed',
            'term': query,
            'retmax': max_results,
            'sort': sort,
            'retmode': 'json'
        }
        if self.email:
            params['email'] = self.email

        response = requests.get(search_url, params=params)
        data = response.json()

        id_list = data.get('esearchresult', {}).get('idlist', [])

        if not id_list:
            return []

        # 第二步：获取论文详细信息
        return self._fetch_details(id_list)

    def _fetch_details(self, id_list: List[str]) -> List[Dict]:
        """
        获取论文详细信息

        Args:
            id_list: 论文ID列表

        Returns:
            论文信息列表
        """
        fetch_url = f"{self.BASE_URL}/efetch.fcgi"
        params = {
            'db': 'pubmed',
            'id': ','.join(id_list),
            'retmode': 'xml'
        }
        if self.email:
            params['email'] = self.email

        response = requests.get(fetch_url, params=params)
        root = ET.fromstring(response.content)

        results = []
        for article in root.findall('.//PubmedArticle'):
            paper_info = self._parse_article(article)
            if paper_info:
                results.append(paper_info)

        return results

    def _parse_article(self, article: ET.Element) -> Optional[Dict]:
        """
        解析单篇文章信息

        Args:
            article: XML元素

        Returns:
            论文信息字典
        """
        try:
            # 获取基本信息
            medline = article.find('.//MedlineCitation')
            article_data = medline.find('.//Article')

            # 标题
            title = article_data.find('.//ArticleTitle')
            title_text = title.text if title is not None else ''

            # 摘要
            abstract = article_data.find('.//Abstract')
            abstract_text = ''
            if abstract is not None:
                abstract_parts = []
                for part in abstract.findall('.//AbstractText'):
                    if part.text:
                        abstract_parts.append(part.text)
                abstract_text = ' '.join(abstract_parts)

            # 作者
            authors = []
            author_list = article_data.find('.//AuthorList')
            if author_list is not None:
                for author in author_list.findall('.//Author'):
                    last_name = author.find('.//LastName')
                    first_name = author.find('.//ForeName')
                    if last_name is not None:
                        name = last_name.text
                        if first_name is not None:
                            name = f"{first_name.text} {name}"
                        authors.append(name)

            # 期刊
            journal = article_data.find('.//Journal')
            journal_title = ''
            if journal is not None:
                title_elem = journal.find('.//Title')
                journal_title = title_elem.text if title_elem is not None else ''

            # 发布日期
            pub_date = article_data.find('.//PubDate')
            date_str = ''
            if pub_date is not None:
                year = pub_date.find('.//Year')
                month = pub_date.find('.//Month')
                day = pub_date.find('.//Day')
                if year is not None:
                    date_str = year.text
                    if month is not None:
                        date_str += f"-{month.text}"
                        if day is not None:
                            date_str += f"-{day.text}"

            # DOI
            doi = ''
            for id_elem in article.findall('.//ArticleId'):
                if id_elem.get('IdType') == 'doi':
                    doi = id_elem.text
                    break

            # PubMed ID
            pmid = medline.find('.//PMID')
            pmid_text = pmid.text if pmid is not None else ''

            return {
                'title': title_text,
                'authors': authors,
                'abstract': abstract_text,
                'journal': journal_title,
                'published': date_str,
                'doi': doi,
                'pmid': pmid_text,
                'url': f"https://pubmed.ncbi.nlm.nih.gov/{pmid_text}/" if pmid_text else ''
            }

        except Exception as e:
            print(f"解析文章时出错: {e}")
            return None

    def search_by_author(self, author: str, max_results: int = 10) -> List[Dict]:
        """
        按作者搜索论文

        Args:
            author: 作者姓名
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        query = f"{author}[Author]"
        return self.search(query, max_results)

    def search_by_journal(self, journal: str, max_results: int = 10) -> List[Dict]:
        """
        按期刊搜索论文

        Args:
            journal: 期刊名称
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        query = f"{journal}[Journal]"
        return self.search(query, max_results)

    def search_recent(self, days: int = 30, max_results: int = 10) -> List[Dict]:
        """
        搜索最近发布的论文

        Args:
            days: 最近几天
            max_results: 最大返回结果数

        Returns:
            论文信息列表
        """
        from datetime import timedelta
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        query = f"{start_date.strftime('%Y/%m/%d')}[Date - Publication] : {end_date.strftime('%Y/%m/%d')}[Date - Publication]"
        return self.search(query, max_results, sort='pub_date')

    def to_dataframe(self, results: List[Dict]) -> pd.DataFrame:
        """
        将搜索结果转换为DataFrame

        Args:
            results: 搜索结果列表

        Returns:
            pandas DataFrame
        """
        return pd.DataFrame(results)

    def print_results(self, results: List[Dict]):
        """
        打印搜索结果

        Args:
            results: 搜索结果列表
        """
        for i, paper in enumerate(results, 1):
            print(f"\n{'='*60}")
            print(f"论文 {i}: {paper['title']}")
            print(f"作者: {', '.join(paper['authors'][:3])}{'...' if len(paper['authors']) > 3 else ''}")
            print(f"期刊: {paper['journal']}")
            print(f"发布日期: {paper['published']}")
            print(f"DOI: {paper['doi']}")
            print(f"摘要: {paper['abstract'][:200]}...")
            print(f"链接: {paper['url']}")


# 使用示例
if __name__ == "__main__":
    # 创建搜索实例
    searcher = PubMedSearch()

    # 搜索论文
    results = searcher.search("machine learning", max_results=5)

    # 打印结果
    searcher.print_results(results)

    # 转换为DataFrame
    df = searcher.to_dataframe(results)
    print("\n\nDataFrame:")
    print(df.head())
