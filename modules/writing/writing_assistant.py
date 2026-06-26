"""
论文写作辅助模块
提供论文润色、语法检查、写作建议等功能
"""

import re
from typing import Dict, List, Tuple
from collections import Counter


class WritingAssistant:
    """论文写作辅助类"""

    # 学术写作常用词
    ACADEMIC_WORDS = {
        "demonstrate", "illustrate", "indicate", "suggest", "reveal",
        "significant", "substantial", "considerable", "notable", "remarkable",
        "furthermore", "moreover", "additionally", "consequently", "therefore",
        "however", "nevertheless", "nonetheless", "conversely", "alternatively",
        "primarily", "essentially", "fundamentally", "essentially", "inherently",
        "approximately", "roughly", "essentially", "essentially", "essentially"
    }

    # 常见语法错误模式
    COMMON_ERRORS = {
        r"\bi\b": "I (should be capitalized)",
        r"\b(good|bad|nice|big|small)\b": "Consider using more academic alternatives",
        r"\b(lots of|a lot of)\b": "Use 'many' or 'numerous' instead",
        r"\b(very|really|extremely)\b": "Avoid intensifiers in academic writing",
        r"\b(thing|stuff|things)\b": "Use specific nouns instead",
        r"\b(can't|don't|won't|isn't|aren't)\b": "Use full forms in academic writing",
        r"\b(affect|effect)\b": "Check usage: affect (verb) vs effect (noun)",
    }

    # 学术写作替代表达
    REPLACEMENTS = {
        "show": ["demonstrate", "illustrate", "indicate", "reveal", "exhibit"],
        "use": ["employ", "utilize", "apply", "implement", "leverage"],
        "important": ["significant", "crucial", "essential", "critical", "vital"],
        "big": ["substantial", "considerable", "significant", "major", "extensive"],
        "small": ["minimal", "negligible", "marginal", "slight", "minor"],
        "get": ["obtain", "acquire", "receive", "derive", "gain"],
        "make": ["create", "produce", "generate", "develop", "construct"],
        "give": ["provide", "supply", "furnish", "present", "offer"],
        "help": ["assist", "facilitate", "aid", "support", "contribute to"],
        "start": ["commence", "initiate", "begin", "launch", "inaugurate"],
        "end": ["conclude", "terminate", "finish", "complete", "finalize"],
        "increase": ["enhance", "augment", "elevate", "amplify", "intensify"],
        "decrease": ["diminish", "reduce", "lessen", "mitigate", "attenuate"],
    }

    # 中英翻译词典（常用学术词汇）
    CN_EN_DICT = {
        "深度学习": "deep learning",
        "机器学习": "machine learning",
        "神经网络": "neural network",
        "卷积神经网络": "convolutional neural network",
        "循环神经网络": "recurrent neural network",
        "自然语言处理": "natural language processing",
        "计算机视觉": "computer vision",
        "强化学习": "reinforcement learning",
        "监督学习": "supervised learning",
        "无监督学习": "unsupervised learning",
        "半监督学习": "semi-supervised learning",
        "迁移学习": "transfer learning",
        "特征提取": "feature extraction",
        "特征选择": "feature selection",
        "模型训练": "model training",
        "模型评估": "model evaluation",
        "过拟合": "overfitting",
        "欠拟合": "underfitting",
        "正则化": "regularization",
        "梯度下降": "gradient descent",
        "反向传播": "backpropagation",
        "损失函数": "loss function",
        "激活函数": "activation function",
        "准确率": "accuracy",
        "精确率": "precision",
        "召回率": "recall",
        "F1分数": "F1 score",
        "数据集": "dataset",
        "训练集": "training set",
        "测试集": "test set",
        "验证集": "validation set",
        "超参数": "hyperparameter",
        "参数": "parameter",
        "权重": "weight",
        "偏置": "bias",
        "优化器": "optimizer",
        "学习率": "learning rate",
        "批次大小": "batch size",
        "迭代次数": "number of iterations",
        "收敛": "convergence",
        "发散": "divergence",
    }

    def __init__(self):
        """初始化写作助手"""
        pass

    def check_grammar(self, text: str) -> Dict:
        """
        检查文本中的语法问题

        Args:
            text: 待检查的文本

        Returns:
            检查结果字典
        """
        issues = []
        lines = text.split('\n')

        for line_num, line in enumerate(lines, 1):
            # 检查常见错误模式
            for pattern, message in self.COMMON_ERRORS.items():
                matches = re.finditer(pattern, line, re.IGNORECASE)
                for match in matches:
                    issues.append({
                        'line': line_num,
                        'column': match.start(),
                        'text': match.group(),
                        'message': message,
                        'type': 'suggestion'
                    })

            # 检查句子长度
            sentences = re.split(r'[.!?]+', line)
            for sent in sentences:
                words = sent.split()
                if len(words) > 40:
                    issues.append({
                        'line': line_num,
                        'column': 0,
                        'text': sent[:50] + '...',
                        'message': f'Sentence too long ({len(words)} words). Consider splitting.',
                        'type': 'warning'
                    })

        return {
            'total_issues': len(issues),
            'issues': issues,
            'score': max(0, 100 - len(issues) * 5)
        }

    def suggest_improvements(self, text: str) -> List[Dict]:
        """
        提供文本改进建议

        Args:
            text: 待改进的文本

        Returns:
            改进建议列表
        """
        suggestions = []
        words = text.lower().split()

        # 检查是否有更学术的替代表达
        for word in set(words):
            if word in self.REPLACEMENTS:
                alternatives = self.REPLACEMENTS[word]
                suggestions.append({
                    'original': word,
                    'alternatives': alternatives,
                    'type': 'vocabulary'
                })

        # 检查重复用词
        word_freq = Counter(words)
        for word, freq in word_freq.items():
            if freq > 3 and len(word) > 3:
                suggestions.append({
                    'word': word,
                    'count': freq,
                    'message': f'Word "{word}" appears {freq} times. Consider varying vocabulary.',
                    'type': 'repetition'
                })

        return suggestions

    def enhance_vocabulary(self, text: str) -> str:
        """
        增强文本词汇多样性

        Args:
            text: 原始文本

        Returns:
            增强后的文本
        """
        enhanced = text

        # 替换简单词汇为学术词汇
        for simple, academic_list in self.REPLACEMENTS.items():
            pattern = r'\b' + simple + r'\b'
            replacement = academic_list[0]  # 使用第一个替代词
            enhanced = re.sub(pattern, replacement, enhanced, flags=re.IGNORECASE)

        return enhanced

    def translate_cn_to_en(self, cn_text: str) -> str:
        """
        简单的中英翻译（基于词典）

        Args:
            cn_text: 中文文本

        Returns:
            英文文本（翻译结果）
        """
        result = cn_text

        # 按长度排序，优先匹配长词
        sorted_dict = sorted(self.CN_EN_DICT.items(), key=lambda x: len(x[0]), reverse=True)

        for cn, en in sorted_dict:
            result = result.replace(cn, en)

        return result

    def translate_en_to_cn(self, en_text: str) -> str:
        """
        简单的英中翻译（基于词典）

        Args:
            en_text: 英文文本

        Returns:
            中文文本（翻译结果）
        """
        result = en_text

        # 按长度排序，优先匹配长词
        sorted_dict = sorted(self.CN_EN_DICT.items(), key=lambda x: len(x[1]), reverse=True)

        for cn, en in sorted_dict:
            result = result.replace(en, cn)

        return result

    def analyze_readability(self, text: str) -> Dict:
        """
        分析文本可读性

        Args:
            text: 待分析的文本

        Returns:
            可读性分析结果
        """
        # 基本统计
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        # 计算平均句子长度
        avg_sentence_length = len(words) / max(len(sentences), 1)

        # 计算平均单词长度
        avg_word_length = sum(len(w) for w in words) / max(len(words), 1)

        # 简化的Flesch Reading Ease
        # 公式：206.835 - 1.015 * (总词数/总句数) - 84.6 * (总音节数/总词数)
        # 这里简化为用单词长度估算音节
        syllables = sum(max(1, len(w) // 3) for w in words)
        flesch_score = 206.835 - 1.015 * avg_sentence_length - 84.6 * (syllables / max(len(words), 1))

        # 评级
        if flesch_score >= 60:
            level = "Easy to read"
        elif flesch_score >= 40:
            level = "Moderately difficult"
        else:
            level = "Difficult to read"

        return {
            'total_words': len(words),
            'total_sentences': len(sentences),
            'avg_sentence_length': round(avg_sentence_length, 1),
            'avg_word_length': round(avg_word_length, 1),
            'flesch_score': round(flesch_score, 1),
            'readability_level': level
        }

    def check_academic_tone(self, text: str) -> Dict:
        """
        检查学术语气

        Args:
            text: 待检查的文本

        Returns:
            检查结果
        """
        issues = []

        # 检查非学术用语
        informal_words = [
            "gonna", "wanna", "gotta", "kinda", "sorta",
            "yeah", "yep", "nope", "ok", "okay",
            "cool", "awesome", "great", "bad", "nice",
            "thing", "stuff", "lots"
        ]

        text_lower = text.lower()
        for word in informal_words:
            if word in text_lower.split():
                issues.append(f"Consider replacing '{word}' with a more formal alternative")

        # 检查第一人称使用
        first_person = re.findall(r'\b(i|me|my|mine|we|us|our|ours)\b', text_lower)
        if len(first_person) > 5:
            issues.append("Consider reducing first-person usage in academic writing")

        # 检查情感词
        emotional_words = ["amazing", "terrible", "wonderful", "horrible", "love", "hate"]
        for word in emotional_words:
            if word in text_lower:
                issues.append(f"Emotional word '{word}' detected. Use neutral language in academic writing.")

        return {
            'formal_score': max(0, 100 - len(issues) * 10),
            'issues': issues
        }

    def generate_structure(self, topic: str) -> Dict:
        """
        生成论文结构建议

        Args:
            topic: 论文主题

        Returns:
            结构建议
        """
        structure = {
            "title": f"A Study on {topic}",
            "sections": [
                {
                    "name": "Abstract",
                    "content": "Brief summary of the paper (150-300 words)",
                    "tips": [
                        "State the problem",
                        "Describe the method",
                        "Highlight key results",
                        "Mention implications"
                    ]
                },
                {
                    "name": "Introduction",
                    "content": "Background and motivation",
                    "tips": [
                        "Provide context",
                        "State the research problem",
                        "Explain significance",
                        "Outline contributions"
                    ]
                },
                {
                    "name": "Related Work",
                    "content": "Review of existing literature",
                    "tips": [
                        "Categorize existing approaches",
                        "Identify gaps",
                        "Position your work"
                    ]
                },
                {
                    "name": "Methodology",
                    "content": "Your proposed approach",
                    "tips": [
                        "Describe the model/algorithm",
                        "Explain key components",
                        "Provide mathematical formulation"
                    ]
                },
                {
                    "name": "Experiments",
                    "content": "Experimental setup and results",
                    "tips": [
                        "Describe datasets",
                        "Explain evaluation metrics",
                        "Compare with baselines",
                        "Analyze results"
                    ]
                },
                {
                    "name": "Conclusion",
                    "content": "Summary and future work",
                    "tips": [
                        "Summarize contributions",
                        "Discuss limitations",
                        "Suggest future directions"
                    ]
                }
            ]
        }

        return structure

    def full_analysis(self, text: str) -> Dict:
        """
        全面分析文本

        Args:
            text: 待分析的文本

        Returns:
            完整分析结果
        """
        return {
            'grammar': self.check_grammar(text),
            'readability': self.analyze_readability(text),
            'academic_tone': self.check_academic_tone(text),
            'suggestions': self.suggest_improvements(text)
        }
