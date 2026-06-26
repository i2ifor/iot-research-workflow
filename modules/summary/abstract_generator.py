"""
文献摘要生成模块
用于自动生成文献摘要和关键词提取
"""

import re
from typing import Dict, List, Optional
from collections import Counter


class AbstractGenerator:
    """文献摘要生成类"""

    def __init__(self):
        """初始化生成器"""
        # 常见停用词
        self.stop_words = {
            # 英文停用词
            "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
            "of", "with", "by", "from", "as", "is", "was", "are", "were", "been",
            "be", "have", "has", "had", "do", "does", "did", "will", "would",
            "could", "should", "may", "might", "shall", "can", "need", "dare",
            "ought", "used", "this", "that", "these", "those", "i", "you", "he",
            "she", "it", "we", "they", "what", "which", "who", "whom", "where",
            "when", "why", "how", "all", "each", "every", "both", "few", "more",
            "most", "other", "some", "such", "no", "not", "only", "own", "same",
            "so", "than", "too", "very", "just", "because", "as", "until", "while",
            "about", "between", "through", "during", "before", "after", "above",
            "below", "to", "from", "up", "down", "in", "out", "on", "off", "over",
            "under", "again", "further", "then", "once", "here", "there",
            "any", "few", "nor", "also", "however", "therefore", "thus", "hence",
            "using", "used", "propose", "proposed", "paper", "presents", "present",
            "method", "methods", "approach", "result", "results", "show", "shows",
            "new", "based", "different", "first", "second", "one", "two", "three",
            # 中文停用词
            "的", "了", "在", "是", "我", "有", "和", "就", "不", "人", "都", "一",
            "一个", "上", "也", "很", "到", "说", "要", "去", "你", "会", "着",
            "没有", "看", "好", "自己", "这", "他", "她", "它", "们", "那",
            # 论文常见无意义词
            "fig", "figure", "table", "eq", "equation", "ref", "et", "al",
            "vol", "pp", "no", "www", "http", "https", "com", "org", "edu",
            "ieee", "acm", "elsevier", "springer", "doi", "abstract", "keywords",
            "introduction", "conclusion", "references", "acknowledgment",
        }

    def extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """
        提取关键词

        Args:
            text: 文本内容
            top_n: 返回前N个关键词

        Returns:
            关键词列表
        """
        # 清理文本：移除URL、DOI、特殊字符
        text = re.sub(r'https?://\S+', '', text)
        text = re.sub(r'doi\s*:\s*\S+', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\[[\d,\s]+\]', '', text)  # 移除引用编号 [1], [2,3]
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        words = text.split()

        # 过滤停用词、短词、纯数字、地名等
        filtered_words = []
        for word in words:
            if (word not in self.stop_words and
                len(word) > 2 and
                not word.isdigit() and
                not re.match(r'^\d+$', word) and
                len(set(word)) > 1):  # 排除如 "aaa" 这样的重复字符
                filtered_words.append(word)

        # 统计词频
        word_freq = Counter(filtered_words)

        # 返回前N个关键词
        return [word for word, freq in word_freq.most_common(top_n)]

    def generate_summary(self, text: str, max_sentences: int = 3) -> str:
        """
        生成文本摘要

        Args:
            text: 文本内容
            max_sentences: 最大句子数

        Returns:
            摘要文本
        """
        # 分句
        sentences = re.split(r"[.!?]+", text)
        sentences = [s.strip() for s in sentences if s.strip()]

        if len(sentences) <= max_sentences:
            return ". ".join(sentences) + "."

        # 计算每个句子的重要性
        sentence_scores = []

        # 提取关键词
        keywords = self.extract_keywords(text, top_n=5)

        for sentence in sentences:
            score = 0
            sentence_lower = sentence.lower()

            # 关键词匹配
            for keyword in keywords:
                if keyword in sentence_lower:
                    score += 1

            # 句子位置（前面的句子更重要）
            sentence_scores.append(score)

        # 选择最重要的句子
        top_sentences = sorted(range(len(sentences)),
                             key=lambda i: sentence_scores[i],
                             reverse=True)[:max_sentences]

        # 按原始顺序排列
        top_sentences.sort()

        # 生成摘要
        summary = ". ".join([sentences[i] for i in top_sentences]) + "."

        return summary

    def generate_keywords_from_paper(self, paper_analysis: Dict) -> Dict:
        """
        从论文分析结果生成关键词

        Args:
            paper_analysis: 论文分析结果

        Returns:
            包含关键词的字典
        """
        full_text = paper_analysis.get("text", {}).get("full_text", "")

        if not full_text:
            return {"keywords": [], "summary": ""}

        # 提取关键词
        keywords = self.extract_keywords(full_text, top_n=15)

        # 生成摘要
        summary = self.generate_summary(full_text, max_sentences=3)

        # 提取短语（简单的n-gram提取）
        phrases = self.extract_phrases(full_text, top_n=10)

        return {
            "keywords": keywords,
            "phrases": phrases,
            "summary": summary
        }

    def extract_phrases(self, text: str, top_n: int = 10) -> List[str]:
        """
        提取短语（简单的n-gram）

        Args:
            text: 文本内容
            top_n: 返回前N个短语

        Returns:
            短语列表
        """
        # 清理文本
        text = re.sub(r'https?://\S+', '', text)
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        words = text.split()

        # 生成2-gram和3-gram
        bigrams = []
        trigrams = []

        for i in range(len(words) - 1):
            if (words[i] not in self.stop_words and
                words[i+1] not in self.stop_words and
                len(words[i]) > 2 and len(words[i+1]) > 2):
                bigrams.append(f"{words[i]} {words[i+1]}")

        for i in range(len(words) - 2):
            if (words[i] not in self.stop_words and
                words[i+1] not in self.stop_words and
                words[i+2] not in self.stop_words and
                len(words[i]) > 2 and len(words[i+1]) > 2 and len(words[i+2]) > 2):
                trigrams.append(f"{words[i]} {words[i+1]} {words[i+2]}")

        bigram_freq = Counter(bigrams)
        trigram_freq = Counter(trigrams)

        all_phrases = []
        for phrase, freq in trigram_freq.most_common(top_n // 2):
            if freq >= 2:  # 只保留出现2次以上的
                all_phrases.append((phrase, freq, 3))
        for phrase, freq in bigram_freq.most_common(top_n // 2):
            if freq >= 2:
                all_phrases.append((phrase, freq, 2))

        all_phrases.sort(key=lambda x: x[1], reverse=True)
        return [phrase for phrase, freq, n in all_phrases[:top_n]]
