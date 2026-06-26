"""
PDF论文解析模块
用于提取PDF论文的文本、图表、公式等信息
"""

import os
import re
from typing import Dict, List, Optional, Tuple
import pdfplumber

# 可选依赖：OCR相关
try:
    from pdf2image import convert_from_path
    import pytesseract
    from PIL import Image
    HAS_OCR = True
except ImportError:
    HAS_OCR = False


class PDFParser:
    """PDF论文解析类"""

    def __init__(self):
        """初始化解析器"""
        pass

    def extract_text(self, pdf_path: str) -> Dict:
        """
        提取PDF文本内容

        Args:
            pdf_path: PDF文件路径

        Returns:
            包含文本信息的字典
        """
        result = {
            'file_path': pdf_path,
            'total_pages': 0,
            'pages': [],
            'full_text': '',
            'metadata': {}
        }

        try:
            with pdfplumber.open(pdf_path) as pdf:
                result['total_pages'] = len(pdf.pages)
                result['metadata'] = pdf.metadata or {}

                full_text = []

                for i, page in enumerate(pdf.pages):
                    page_text = page.extract_text() or ''

                    # 改善文本格式：添加换行
                    page_text = re.sub(r'([.!?])\s+([A-Z])', r'\1\n\2', page_text)
                    page_text = re.sub(r'(\w)\n(\w)', r'\1 \2', page_text)

                    full_text.append(page_text)

                    result['pages'].append({
                        'page_number': i + 1,
                        'text': page_text,
                        'chars': len(page_text)
                    })

                result['full_text'] = '\n\n'.join(full_text)

        except Exception as e:
            print(f"提取文本时出错: {e}")
            result['error'] = str(e)

        return result

    def extract_tables(self, pdf_path: str) -> List[Dict]:
        """
        提取PDF中的表格

        Args:
            pdf_path: PDF文件路径

        Returns:
            表格信息列表
        """
        tables = []

        try:
            with pdfplumber.open(pdf_path) as pdf:
                for i, page in enumerate(pdf.pages):
                    page_tables = page.extract_tables()

                    for j, table in enumerate(page_tables):
                        if table and len(table) > 0:
                            # 过滤掉全是None的表格
                            has_content = False
                            for row in table:
                                if row and any(cell for cell in row if cell):
                                    has_content = True
                                    break

                            if has_content:
                                # 清理表格数据
                                cleaned_table = []
                                for row in table:
                                    cleaned_row = [str(cell) if cell else '' for cell in row]
                                    cleaned_table.append(cleaned_row)

                                tables.append({
                                    'page_number': i + 1,
                                    'table_index': j + 1,
                                    'data': cleaned_table,
                                    'rows': len(cleaned_table),
                                    'cols': len(cleaned_table[0]) if cleaned_table else 0
                                })

        except Exception as e:
            print(f"提取表格时出错: {e}")

        return tables

    def extract_images(self, pdf_path: str, output_dir: str = None) -> List[Dict]:
        """
        提取PDF中的图片

        Args:
            pdf_path: PDF文件路径
            output_dir: 图片输出目录

        Returns:
            图片信息列表
        """
        if not HAS_OCR:
            print("图片提取功能需要安装 pdf2image 库")
            return []

        images = []

        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(pdf_path), 'images')

        os.makedirs(output_dir, exist_ok=True)

        try:
            # 使用pdf2image将PDF转换为图片
            pil_images = convert_from_path(pdf_path)

            for i, image in enumerate(pil_images):
                image_path = os.path.join(output_dir, f"page_{i+1}.png")
                image.save(image_path, 'PNG')

                images.append({
                    'page_number': i + 1,
                    'image_path': image_path,
                    'width': image.width,
                    'height': image.height
                })

        except Exception as e:
            print(f"提取图片时出错: {e}")

        return images

    def extract_references(self, pdf_path: str) -> List[Dict]:
        """
        提取PDF中的参考文献

        Args:
            pdf_path: PDF文件路径

        Returns:
            参考文献列表
        """
        references = []

        try:
            text_data = self.extract_text(pdf_path)
            full_text = text_data['full_text']

            # 查找参考文献部分
            ref_patterns = [
                r'(?:References|REFERENCES|Bibliography|BIBLIOGRAPHY)\s*\n(.*?)(?:\n\s*(?:Appendix|APPENDIX)|$)',
                r'\[\d+\].*?(?=\[\d+\]|\Z)'
            ]

            for pattern in ref_patterns:
                matches = re.findall(pattern, full_text, re.DOTALL | re.IGNORECASE)
                if matches:
                    for match in matches:
                        # 按编号分割参考文献
                        ref_list = re.split(r'\[(\d+)\]', match)
                        for k in range(1, len(ref_list), 2):
                            if k + 1 < len(ref_list):
                                ref_num = ref_list[k]
                                ref_text = ref_list[k + 1].strip()
                                if ref_text:
                                    references.append({
                                        'number': int(ref_num),
                                        'text': ref_text
                                    })
                    break

        except Exception as e:
            print(f"提取参考文献时出错: {e}")

        return references

    def extract_sections(self, pdf_path: str) -> List[Dict]:
        """
        提取PDF中的章节结构

        Args:
            pdf_path: PDF文件路径

        Returns:
            章节信息列表
        """
        sections = []

        try:
            text_data = self.extract_text(pdf_path)
            full_text = text_data['full_text']

            # 查找章节标题
            section_patterns = [
                r'^(?:\d+\.?\s+)?(?:Introduction|INTRODUCTION)',
                r'^(?:\d+\.?\s+)?(?:Related Work|RELATED WORK)',
                r'^(?:\d+\.?\s+)?(?:Methodology|METHOD|METHODOLOGY)',
                r'^(?:\d+\.?\s+)?(?:Experiments|EXPERIMENTS|Experimental Results)',
                r'^(?:\d+\.?\s+)?(?:Results|RESULTS)',
                r'^(?:\d+\.?\s+)?(?:Discussion|DISCUSSION)',
                r'^(?:\d+\.?\s+)?(?:Conclusion|CONCLUSION)',
                r'^(?:\d+\.?\s+)?(?:Abstract|ABSTRACT)'
            ]

            lines = full_text.split('\n')
            current_section = None

            for line in lines:
                line = line.strip()
                if not line:
                    continue

                # 检查是否是章节标题
                for pattern in section_patterns:
                    if re.match(pattern, line, re.IGNORECASE):
                        if current_section:
                            sections.append(current_section)

                        current_section = {
                            'title': line,
                            'content': ''
                        }
                        break

                # 如果是当前章节的内容
                if current_section and not any(re.match(p, line, re.IGNORECASE) for p in section_patterns):
                    current_section['content'] += line + '\n'

            # 添加最后一个章节
            if current_section:
                sections.append(current_section)

        except Exception as e:
            print(f"提取章节时出错: {e}")

        return sections

    def extract_metadata(self, pdf_path: str) -> Dict:
        """
        提取PDF元数据

        Args:
            pdf_path: PDF文件路径

        Returns:
            元数据字典
        """
        metadata = {
            'file_path': pdf_path,
            'file_size_mb': round(os.path.getsize(pdf_path) / (1024 * 1024), 2)
        }

        try:
            with pdfplumber.open(pdf_path) as pdf:
                pdf_metadata = pdf.metadata or {}
                metadata.update(pdf_metadata)
                metadata['total_pages'] = len(pdf.pages)

        except Exception as e:
            print(f"提取元数据时出错: {e}")

        return metadata

    def ocr_image(self, image_path: str) -> str:
        """
        对图片进行OCR识别

        Args:
            image_path: 图片文件路径

        Returns:
            识别出的文本
        """
        if not HAS_OCR:
            return "OCR功能需要安装 pytesseract 和 pdf2image 库"

        try:
            from PIL import Image
            image = Image.open(image_path)
            text = pytesseract.image_to_string(image)
            return text
        except Exception as e:
            print(f"OCR识别时出错: {e}")
            return ""

    def analyze_paper(self, pdf_path: str) -> Dict:
        """
        全面分析论文

        Args:
            pdf_path: PDF文件路径

        Returns:
            分析结果字典
        """
        print(f"正在分析论文: {pdf_path}")

        analysis = {
            'metadata': self.extract_metadata(pdf_path),
            'text': self.extract_text(pdf_path),
            'tables': self.extract_tables(pdf_path),
            'references': self.extract_references(pdf_path),
            'sections': self.extract_sections(pdf_path)
        }

        # 提取摘要
        full_text = analysis['text']['full_text']
        abstract_match = re.search(r'(?:Abstract|ABSTRACT)\s*\n(.*?)(?:\n\s*(?:Introduction|INTRODUCTION|Keywords|KEYWORDS)|$)',
                                  full_text, re.DOTALL | re.IGNORECASE)
        if abstract_match:
            analysis['abstract'] = abstract_match.group(1).strip()
        else:
            analysis['abstract'] = ''

        print(f"分析完成:")
        print(f"  - 总页数: {analysis['metadata']['total_pages']}")
        print(f"  - 文件大小: {analysis['metadata']['file_size_mb']} MB")
        print(f"  - 表格数量: {len(analysis['tables'])}")
        print(f"  - 参考文献数量: {len(analysis['references'])}")
        print(f"  - 章节数量: {len(analysis['sections'])}")

        return analysis


# 使用示例
if __name__ == "__main__":
    # 创建解析器实例
    parser = PDFParser()

    # 示例：分析PDF文件
    # 注意：需要实际的PDF文件才能运行
    # analysis = parser.analyze_paper("example.pdf")
    # print(analysis)
