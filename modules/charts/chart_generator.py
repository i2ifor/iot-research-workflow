"""
图表生成模块
用于生成科研图表，支持MATLAB和Python绘图
"""

import os
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")  # 非交互式后端
import numpy as np
from typing import Dict, List, Optional, Tuple
import json


class ChartGenerator:
    """图表生成类"""

    def __init__(self, output_dir: str = "../data/charts"):
        """
        初始化图表生成器

        Args:
            output_dir: 图表输出目录
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

        # 设置中文字体
        plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "Arial Unicode MS"]
        plt.rcParams["axes.unicode_minus"] = False

        # 设置默认样式
        plt.style.use("seaborn-v0_8-whitegrid")

    def plot_line_chart(self, x_data: List, y_data: List, title: str = "",
                       xlabel: str = "", ylabel: str = "",
                       filename: str = "line_chart.png") -> str:
        """绘制折线图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(x_data, y_data, marker="o", linewidth=2, markersize=6)
        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"折线图已保存: {filepath}")
        return filepath

    def plot_bar_chart(self, categories: List, values: List, title: str = "",
                      xlabel: str = "", ylabel: str = "",
                      filename: str = "bar_chart.png") -> str:
        """绘制柱状图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(categories, values, color="steelblue", alpha=0.8)
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f"{height:.2f}", ha="center", va="bottom")
        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"柱状图已保存: {filepath}")
        return filepath

    def plot_scatter_chart(self, x_data: List, y_data: List, title: str = "",
                          xlabel: str = "", ylabel: str = "",
                          filename: str = "scatter_chart.png") -> str:
        """绘制散点图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.scatter(x_data, y_data, alpha=0.6, edgecolors="w", s=100)
        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"散点图已保存: {filepath}")
        return filepath

    def plot_pie_chart(self, labels: List, sizes: List, title: str = "",
                      filename: str = "pie_chart.png") -> str:
        """绘制饼图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = plt.cm.Set3(np.linspace(0, 1, len(labels)))
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors,
                                         autopct="%1.1f%%", startangle=90)
        ax.set_title(title, fontsize=14, fontweight="bold")
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"饼图已保存: {filepath}")
        return filepath

    def plot_heatmap(self, data: List[List], title: str = "",
                    xlabel: str = "", ylabel: str = "",
                    filename: str = "heatmap.png") -> str:
        """绘制热力图"""
        fig, ax = plt.subplots(figsize=(10, 6))
        im = ax.imshow(data, cmap="YlOrRd")
        plt.colorbar(im)
        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"热力图已保存: {filepath}")
        return filepath

    def plot_subplots(self, data_list: List[Dict], title: str = "",
                     filename: str = "subplots.png") -> str:
        """绘制子图"""
        n = len(data_list)
        cols = 2
        rows = (n + 1) // 2
        fig, axes = plt.subplots(rows, cols, figsize=(12, 4 * rows))
        axes = axes.flatten() if n > 1 else [axes]
        for i, data in enumerate(data_list):
            ax = axes[i]
            ax.plot(data["x"], data["y"], marker="o")
            ax.set_title(data.get("title", f"子图 {i+1}"))
            ax.set_xlabel(data.get("xlabel", "X"))
            ax.set_ylabel(data.get("ylabel", "Y"))
        for i in range(n, len(axes)):
            axes[i].set_visible(False)
        fig.suptitle(title, fontsize=16, fontweight="bold")
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"子图已保存: {filepath}")
        return filepath

    def create_publication_figure(self, figure_data: Dict, output_format: str = "png") -> str:
        """创建符合出版标准的图表"""
        plt.rcParams.update({
            "font.size": 10, "axes.titlesize": 12, "axes.labelsize": 10,
            "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
            "figure.dpi": 300, "savefig.dpi": 300, "savefig.format": output_format
        })
        chart_type = figure_data.get("type", "line")
        if chart_type == "line":
            return self.plot_line_chart(figure_data["x"], figure_data["y"],
                figure_data.get("title", ""), figure_data.get("xlabel", ""),
                figure_data.get("ylabel", ""), f"publication_chart.{output_format}")
        elif chart_type == "bar":
            return self.plot_bar_chart(figure_data["categories"], figure_data["values"],
                figure_data.get("title", ""), figure_data.get("xlabel", ""),
                figure_data.get("ylabel", ""), f"publication_chart.{output_format}")
        elif chart_type == "scatter":
            return self.plot_scatter_chart(figure_data["x"], figure_data["y"],
                figure_data.get("title", ""), figure_data.get("xlabel", ""),
                figure_data.get("ylabel", ""), f"publication_chart.{output_format}")
        else:
            raise ValueError(f"不支持的图表类型: {chart_type}")

    def generate_matlab_script(self, data: Dict, script_name: str = "matlab_script.m") -> str:
        """生成MATLAB脚本"""
        script_content = f"""% MATLAB脚本 - 自动生成
% 数据: {data.get("title", "")}

clear; clc; close all;

x = {data.get("x", [1, 2, 3, 4, 5])};
y = {data.get("y", [1, 4, 9, 16, 25])};

figure;
plot(x, y, "-o", "LineWidth", 2, "MarkerSize", 6);
title("{data.get("title", "MATLAB图表")}");
xlabel("{data.get("xlabel", "X轴")}");
ylabel("{data.get("ylabel", "Y轴")}");
grid on;
saveas(gcf, "{data.get("output", "matlab_figure")}.png");
"""
        script_path = os.path.join(self.output_dir, script_name)
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(script_content)
        print(f"MATLAB脚本已生成: {script_path}")
        return script_path
