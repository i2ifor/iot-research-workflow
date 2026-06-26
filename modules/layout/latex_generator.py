"""
LaTeX排版模块
用于生成学术论文的LaTeX源码和PDF
"""

import os
import re
from typing import Dict, List, Optional
from datetime import datetime


class LaTeXGenerator:
    """LaTeX论文生成类"""

    def __init__(self, output_dir: str = "../data/latex"):
        """
        初始化生成器

        Args:
            output_dir: 输出目录
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate_paper(self, title: str, authors: List[str], abstract: str,
                      sections: List[Dict], references: List[str] = None,
                      filename: str = "paper.tex") -> str:
        """
        生成完整论文LaTeX源码

        Args:
            title: 论文标题
            authors: 作者列表
            abstract: 摘要
            sections: 章节列表，每个元素包含title和content
            references: 参考文献列表
            filename: 输出文件名

        Returns:
            生成的.tex文件路径
        """
        # 生成作者格式
        author_lines = []
        for a in authors:
            author_lines.append(f"\\author{{{a}}}")
        author_str = " \\\\\n".join(author_lines)

        # 生成章节
        sections_str = ""
        for section in sections:
            sections_str += f"\n\\section{{{section['title']}}}\n{section['content']}\n"

        # 生成参考文献
        refs_str = ""
        if references:
            refs_str = "\\begin{thebibliography}{99}\n"
            for i, ref in enumerate(references, 1):
                refs_str += f"\\bibitem{{ref{i}}} {ref}\n"
            refs_str += "\\end{thebibliography}"

        # LaTeX模板
        latex_code = f"""\\documentclass[12pt,a4paper]{{article}}

% 中文支持
\\usepackage{{ctex}}

% 数学公式
\\usepackage{{amsmath,amssymb,amsfonts}}

% 图形
\\usepackage{{graphicx}}
\\usepackage{{float}}

% 表格
\\usepackage{{booktabs}}
\\usepackage{{array}}

% 链接
\\usepackage{{hyperref}}
\\hypersetup{{
    colorlinks=true,
    linkcolor=blue,
    filecolor=magenta,
    urlcolor=cyan,
}}

% 页边距
\\usepackage[margin=2.5cm]{{geometry}}

% 行距
\\usepackage{{setspace}}
\\onehalfspacing

% 标题信息
\\title{{{title}}}
{author_str}
\\date{{\\today}}

\\begin{{document}}

% 生成标题
\\maketitle

% 摘要
\\begin{{abstract}}
{abstract}
\\end{{abstract}}

\\tableofcontents
\\newpage

% 正文
{sections_str}

% 参考文献
{refs_str}

\\end{{document}}
"""

        # 保存文件
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(latex_code)

        print(f"LaTeX文件已生成: {filepath}")
        return filepath

    def generate_ieee(self, title: str, authors: List[str], abstract: str,
                     sections: List[Dict], filename: str = "ieee_paper.tex") -> str:
        """
        生成IEEE格式论文

        Args:
            title: 论文标题
            authors: 作者列表
            abstract: 摘要
            sections: 章节列表
            filename: 输出文件名

        Returns:
            生成的.tex文件路径
        """
        # 章节内容
        sections_str = ""
        for section in sections:
            sections_str += f"\\section{{{section['title']}}}\n{section['content']}\n\n"

        # IEEE格式模板
        latex_code = f"""\\documentclass[conference]{{IEEEtran}}

% 数学公式
\\usepackage{{amsmath,amssymb}}

% 图形
\\usepackage{{graphicx}}
\\usepackage{{cite}}

% 链接
\\usepackage{{url}}

\\title{{{title}}}

\\begin{{document}}
\\maketitle

\\begin{{abstract}}
{abstract}
\\end{{abstract}}

\\begin{{IEEEkeywords}}
deep learning, neural networks, machine learning
\\end{{IEEEkeywords}}

{sections_str}
\\end{{document}}
"""

        # 保存文件
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(latex_code)

        print(f"IEEE格式论文已生成: {filepath}")
        return filepath

    def generate_from_markdown(self, markdown_content: str,
                              title: str = "论文标题",
                              authors: List[str] = None,
                              filename: str = "from_markdown.tex") -> str:
        """
        从Markdown内容生成LaTeX

        Args:
            markdown_content: Markdown格式内容
            title: 论文标题
            authors: 作者列表
            filename: 输出文件名

        Returns:
            生成的.tex文件路径
        """
        if authors is None:
            authors = ["作者姓名"]

        # 简单的Markdown到LaTeX转换
        latex_content = markdown_content

        # 转换标题
        latex_content = re.sub(r'^# (.+)$', r'\\section{\1}', latex_content, flags=re.MULTILINE)
        latex_content = re.sub(r'^## (.+)$', r'\\subsection{\1}', latex_content, flags=re.MULTILINE)
        latex_content = re.sub(r'^### (.+)$', r'\\subsubsection{\1}', latex_content, flags=re.MULTILINE)

        # 转换粗体和斜体
        latex_content = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', latex_content)
        latex_content = re.sub(r'\*(.+?)\*', r'\\textit{\1}', latex_content)

        # 生成完整文档
        author_str = " & ".join(authors)
        full_latex = f"""\\documentclass[12pt,a4paper]{{article}}
\\usepackage{{ctex}}
\\usepackage{{amsmath}}
\\usepackage{{graphicx}}
\\usepackage{{hyperref}}

\\title{{{title}}}
\\author{{{author_str}}}
\\date{{\\today}}

\\begin{{document}}
\\maketitle

{latex_content}

\\end{{document}}
"""

        # 保存文件
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(full_latex)

        print(f"Markdown转换完成: {filepath}")
        return filepath

    def generate_bibtex(self, references: List[Dict], filename: str = "refs.bib") -> str:
        """
        生成BibTeX参考文献文件

        Args:
            references: 参考文献列表
            filename: 输出文件名

        Returns:
            生成的.bib文件路径
        """
        bib_content = ""

        for i, ref in enumerate(references, 1):
            key = ref.get("key", f"ref{i}")
            entry_type = ref.get("type", "article")

            bib_content += f"@{entry_type}{{{key},\n"
            bib_content += f"  author = {{{ref.get('authors', 'Unknown')}}},\n"
            bib_content += f"  title = {{{ref.get('title', 'No title')}}},\n"
            bib_content += f"  year = {{{ref.get('year', '2024')}}},\n"

            if ref.get("journal"):
                bib_content += f"  journal = {{{ref['journal']}}},\n"
            if ref.get("volume"):
                bib_content += f"  volume = {{{ref['volume']}}},\n"
            if ref.get("pages"):
                bib_content += f"  pages = {{{ref['pages']}}},\n"
            if ref.get("doi"):
                bib_content += f"  doi = {{{ref['doi']}}},\n"

            bib_content += "}\n\n"

        # 保存文件
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(bib_content)

        print(f"BibTeX文件已生成: {filepath}")
        return filepath

    def create_template(self, template_type: str = "standard") -> str:
        """
        创建论文模板

        Args:
            template_type: 模板类型 (standard, ieee)

        Returns:
            生成的模板文件路径
        """
        # 示例章节
        sections = [
            {"title": "引言", "content": "在此处填写引言内容..."},
            {"title": "相关工作", "content": "在此处填写相关工作内容..."},
            {"title": "方法", "content": "在此处填写方法内容..."},
            {"title": "实验", "content": "在此处填写实验内容..."},
            {"title": "结论", "content": "在此处填写结论内容..."}
        ]

        # 示例参考文献
        references = [
            "Smith, J. (2023). Deep Learning Survey. Journal of AI, 10(2), 123-145.",
            "Johnson, A. et al. (2022). Neural Networks Review. ML Magazine, 5(1), 67-89."
        ]

        if template_type == "ieee":
            return self.generate_ieee(
                title="论文标题（请修改）",
                authors=["作者1", "作者2"],
                abstract="在此处填写摘要内容...",
                sections=sections,
                filename="ieee_template.tex"
            )
        else:
            return self.generate_paper(
                title="论文标题（请修改）",
                authors=["作者1", "作者2"],
                abstract="在此处填写摘要内容...",
                sections=sections,
                references=references,
                filename="standard_template.tex"
            )
