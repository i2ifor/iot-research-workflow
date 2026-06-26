"""
PDF论文下载模块
用于下载学术论文的PDF文件
"""

import os
import requests
import time
from typing import List, Dict, Optional
from urllib.parse import urlparse, unquote
import re


class PDFDownloader:
    """PDF论文下载类"""

    def __init__(self, download_dir: str = "../data/papers"):
        """
        初始化下载器

        Args:
            download_dir: 下载目录
        """
        self.download_dir = download_dir
        self._ensure_download_dir()

    def _ensure_download_dir(self):
        """确保下载目录存在"""
        os.makedirs(self.download_dir, exist_ok=True)

    def _sanitize_filename(self, filename: str) -> str:
        """
        清理文件名，移除非法字符

        Args:
            filename: 原始文件名

        Returns:
            清理后的文件名
        """
        # 移除或替换非法字符
        illegal_chars = r'[<>:"/\\|?*]'
        filename = re.sub(illegal_chars, '_', filename)

        # 限制长度
        if len(filename) > 200:
            filename = filename[:200]

        return filename

    def download_pdf(self, url: str, filename: str = None, overwrite: bool = False) -> Optional[str]:
        """
        下载单个PDF文件

        Args:
            url: PDF文件URL
            filename: 保存的文件名（可选）
            overwrite: 是否覆盖已存在的文件

        Returns:
            下载成功返回文件路径，失败返回None
        """
        try:
            # 生成文件名
            if filename is None:
                # 从URL提取文件名
                parsed_url = urlparse(url)
                filename = unquote(os.path.basename(parsed_url.path))

                # 如果文件名为空或不是PDF，生成默认文件名
                if not filename or not filename.lower().endswith('.pdf'):
                    filename = f"paper_{int(time.time())}.pdf"

            # 清理文件名
            filename = self._sanitize_filename(filename)

            # 确保文件名以.pdf结尾
            if not filename.lower().endswith('.pdf'):
                filename += '.pdf'

            # 完整文件路径
            filepath = os.path.join(self.download_dir, filename)

            # 检查文件是否已存在
            if os.path.exists(filepath) and not overwrite:
                print(f"文件已存在: {filepath}")
                return filepath

            # 下载文件
            print(f"正在下载: {url}")
            response = requests.get(url, stream=True, timeout=30)
            response.raise_for_status()

            # 写入文件
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)

            print(f"下载完成: {filepath}")
            return filepath

        except requests.exceptions.RequestException as e:
            print(f"下载失败: {url}")
            print(f"错误信息: {e}")
            return None
        except Exception as e:
            print(f"下载过程中出现错误: {e}")
            return None

    def download_papers(self, papers: List[Dict], url_key: str = 'pdf_url',
                       filename_key: str = 'title', overwrite: bool = False) -> List[Dict]:
        """
        批量下载论文

        Args:
            papers: 论文信息列表
            url_key: PDF URL的键名
            filename_key: 文件名的键名
            overwrite: 是否覆盖已存在的文件

        Returns:
            下载结果列表
        """
        results = []

        for i, paper in enumerate(papers, 1):
            url = paper.get(url_key)
            if not url:
                print(f"论文 {i}: 没有PDF链接，跳过")
                results.append({
                    'paper': paper,
                    'success': False,
                    'error': '没有PDF链接'
                })
                continue

            # 生成文件名
            filename = paper.get(filename_key, f"paper_{i}")

            # 下载文件
            filepath = self.download_pdf(url, filename, overwrite)

            if filepath:
                results.append({
                    'paper': paper,
                    'success': True,
                    'filepath': filepath
                })
            else:
                results.append({
                    'paper': paper,
                    'success': False,
                    'error': '下载失败'
                })

            # 避免请求过快
            time.sleep(1)

        return results

    def download_from_search_results(self, search_results: List[Dict],
                                   source: str = 'arxiv') -> List[Dict]:
        """
        从搜索结果下载论文

        Args:
            search_results: 搜索结果列表
            source: 来源 ('arxiv', 'pubmed')

        Returns:
            下载结果列表
        """
        if source == 'arxiv':
            return self.download_papers(search_results,
                                      url_key='pdf_url',
                                      filename_key='title')
        elif source == 'pubmed':
            # PubMed 需要通过 DOI 或 PMID 获取 PDF
            # 这里需要额外的逻辑来获取 PDF 链接
            print("PubMed PDF 下载需要额外配置")
            return []
        else:
            print(f"不支持的来源: {source}")
            return []

    def get_downloaded_files(self) -> List[str]:
        """
        获取已下载的文件列表

        Returns:
            文件路径列表
        """
        files = []
        for file in os.listdir(self.download_dir):
            if file.lower().endswith('.pdf'):
                files.append(os.path.join(self.download_dir, file))
        return files

    def get_download_stats(self) -> Dict:
        """
        获取下载统计信息

        Returns:
            统计信息字典
        """
        files = self.get_downloaded_files()
        total_size = sum(os.path.getsize(f) for f in files)

        return {
            'total_files': len(files),
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'download_dir': self.download_dir
        }


# 使用示例
if __name__ == "__main__":
    # 创建下载器实例
    downloader = PDFDownloader()

    # 示例：从 arXiv 搜索结果下载
    sample_papers = [
        {
            'title': 'Attention Is All You Need',
            'pdf_url': 'https://arxiv.org/pdf/1706.03762.pdf'
        },
        {
            'title': 'BERT: Pre-training of Deep Bidirectional Transformers',
            'pdf_url': 'https://arxiv.org/pdf/1810.04805.pdf'
        }
    ]

    # 下载论文
    results = downloader.download_papers(sample_papers)

    # 打印结果
    for result in results:
        if result['success']:
            print(f"✓ 下载成功: {result['filepath']}")
        else:
            print(f"✗ 下载失败: {result['error']}")

    # 打印统计信息
    stats = downloader.get_download_stats()
    print(f"\n下载统计:")
    print(f"  文件数量: {stats['total_files']}")
    print(f"  总大小: {stats['total_size_mb']} MB")
