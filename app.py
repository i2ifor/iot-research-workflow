"""
IoT科研工作流 - 工业科技版
为物联网工程专业学生设计
"""

import sys
sys.path.append(".")

import streamlit as st
import pandas as pd
import os

# ==================== Font Awesome 图标函数 ====================
# 名称映射：内部名 -> Font Awesome 类名
_FA_MAP = {
    "wifi": "fa-wifi", "code": "fa-code", "search": "fa-magnifying-glass",
    "chart": "fa-chart-column", "doc": "fa-file", "pen": "fa-pen-nib",
    "folder": "fa-folder", "tool": "fa-wrench", "book": "fa-book",
    "target": "fa-bullseye", "radar": "fa-chart-pie", "cpu": "fa-microchip",
    "zap": "fa-bolt", "terminal": "fa-terminal", "database": "fa-database",
    "cloud": "fa-cloud", "download": "fa-download", "save": "fa-floppy-disk",
    "trash": "fa-trash", "check": "fa-check", "x": "fa-xmark",
    "alert": "fa-triangle-exclamation", "info": "fa-circle-info",
    "star": "fa-star", "settings": "fa-gear", "refresh": "fa-rotate",
    "globe": "fa-globe", "link": "fa-link", "user": "fa-user",
    "copy": "fa-copy", "key": "fa-key", "list": "fa-list",
    "ruler": "fa-ruler", "eye": "fa-eye", "tag": "fa-tag",
    "home": "fa-house", "home-sm": "fa-house", "edit": "fa-pen-to-square",
    "file-text": "fa-file-lines", "factory": "fa-industry",
    "sprout": "fa-seedling", "car": "fa-car", "building": "fa-building",
    "gamepad": "fa-gamepad", "pie-chart": "fa-chart-pie",
    "scatter": "fa-braille", "bar-chart": "fa-chart-column",
    "line-chart": "fa-chart-line", "layout": "fa-table-cells-large",
    "help-circle": "fa-circle-question", "filter": "fa-filter",
}

def icon(name, size=20, color="#374151"):
    """返回 Font Awesome 图标 HTML"""
    fa_class = _FA_MAP.get(name, f"fa-circle")
    return f'<i class="fa-solid {fa_class}" style="font-size:{size}px;color:{color};vertical-align:middle;"></i>'

# ==================== 页面配置 ====================
st.set_page_config(
    page_title="IoT科研工作流",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== 高端设计系统 ====================
st.markdown("""
<style>
    /* ========== 设计令牌 ========== */
    :root {
        --c-bg: #fafbfc;
        --c-surface: #ffffff;
        --c-surface-hover: #f8f9fb;
        --c-border: #e8ecf1;
        --c-border-light: #f0f2f5;
        --c-text-primary: #0f172a;
        --c-text-secondary: #64748b;
        --c-text-tertiary: #94a3b8;
        --c-accent: #4f46e5;
        --c-accent-light: #eef2ff;
        --c-accent-hover: #4338ca;
        --c-success: #059669;
        --c-warning: #d97706;
        --c-error: #dc2626;
        --shadow-xs: 0 1px 2px rgba(0,0,0,0.04);
        --shadow-sm: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
        --shadow-md: 0 4px 6px -1px rgba(0,0,0,0.06), 0 2px 4px -2px rgba(0,0,0,0.04);
        --shadow-lg: 0 10px 15px -3px rgba(0,0,0,0.06), 0 4px 6px -4px rgba(0,0,0,0.04);
        --radius-sm: 6px;
        --radius-md: 10px;
        --radius-lg: 14px;
        --radius-xl: 20px;
    }

    /* ========== 全局 ========== */
    .stApp { background: var(--c-bg); }
    .main .block-container { padding-top: 1.5rem; max-width: 100%; }

    /* ========== 排版 ========== */
    h1 { color: var(--c-text-primary) !important; font-size: 1.75rem !important; font-weight: 700 !important; letter-spacing: -0.025em !important; border: none !important; padding: 0 !important; margin-bottom: 6px !important; line-height: 1.3 !important; }
    h2 { color: var(--c-text-primary) !important; font-size: 1.2rem !important; font-weight: 600 !important; letter-spacing: -0.015em !important; }
    h3 { color: var(--c-text-secondary) !important; font-size: 1rem !important; font-weight: 500 !important; }
    h4 { color: var(--c-text-secondary) !important; font-weight: 500 !important; }

    /* ========== 多选标签 ========== */
    [data-baseweb="tag"] { background-color: var(--c-accent-light) !important; color: var(--c-accent) !important; border: 1px solid #c7d2fe !important; border-radius: 6px !important; }
    [data-baseweb="tag"] span[aria-hidden="true"] { color: var(--c-accent) !important; }
    [data-baseweb="select"] { border-color: var(--c-border) !important; border-radius: var(--radius-sm) !important; }
    [data-baseweb="select"]:focus-within { border-color: var(--c-accent) !important; box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.08) !important; }
    [data-baseweb="tab-highlight"] { background-color: var(--c-accent) !important; }

    /* ========== Tab ========== */
    .stTabs [data-baseweb="tab-list"] { gap: 2px; background: #f1f5f9; border-radius: var(--radius-md); padding: 3px; }
    .stTabs [data-baseweb="tab"] { border-radius: 8px; background: transparent; color: var(--c-text-secondary) !important; font-weight: 500; border: none !important; padding: 10px 20px; font-size: 0.9rem !important; }
    .stTabs [data-baseweb="tab"]:hover { color: var(--c-text-primary) !important; background: rgba(255,255,255,0.5); }
    .stTabs [aria-selected="true"] { background: #ffffff !important; color: var(--c-text-primary) !important; box-shadow: var(--shadow-sm); font-weight: 600 !important; }

    /* ========== 输入框 ========== */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div { border-radius: var(--radius-sm) !important; border-color: var(--c-border) !important; transition: all 0.2s ease !important; }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus { border-color: var(--c-accent) !important; box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.08) !important; }

    /* ========== 消息框 ========== */
    .stAlert { border-radius: var(--radius-md) !important; border-left-width: 3px !important; }
    .stSuccess { border-left-color: var(--c-success) !important; }
    .stWarning { border-left-color: var(--c-warning) !important; }
    .stError { border-left-color: var(--c-error) !important; }

    /* ========== Expander ========== */
    .streamlit-expanderHeader { background: var(--c-surface) !important; border: 1px solid var(--c-border) !important; border-radius: var(--radius-md) !important; color: var(--c-text-primary) !important; font-weight: 500 !important; transition: all 0.15s ease !important; }
    .streamlit-expanderHeader:hover { border-color: #c7d2fe !important; background: var(--c-surface-hover) !important; }

    /* ========== Checkbox ========== */
    .stCheckbox > label > div[data-baseweb="checkbox"] > div { border-color: #d1d5db !important; border-radius: 6px !important; }
    .stCheckbox > label > div[data-baseweb="checkbox"] > div[aria-checked="true"] { background: var(--c-accent) !important; border-color: var(--c-accent) !important; }
    .stCheckbox > label > div[data-baseweb="checkbox"] > div[aria-checked="true"] svg { fill: white !important; stroke: white !important; }
    .stCheckbox > label span { font-size: 0.9rem !important; color: var(--c-text-secondary) !important; font-weight: 400 !important; }

    /* ========== 表格 ========== */
    .stDataFrame { border-radius: var(--radius-md) !important; border: 1px solid var(--c-border) !important; overflow: hidden !important; box-shadow: var(--shadow-xs) !important; }

    /* ========== Metric ========== */
    [data-testid="stMetric"] { background: var(--c-surface); padding: 20px; border-radius: var(--radius-md); border: 1px solid var(--c-border); box-shadow: var(--shadow-xs); }
    [data-testid="stMetricValue"] { color: var(--c-accent) !important; font-weight: 700 !important; letter-spacing: -0.02em !important; }
    [data-testid="stMetricLabel"] { color: var(--c-text-secondary) !important; font-weight: 500 !important; }

    /* ========== 分割线 ========== */
    hr { border: none; height: 1px; background: var(--c-border-light); margin: 2rem 0; }

    /* ========== 代码块 ========== */
    .stCode { border-radius: var(--radius-sm) !important; border: 1px solid var(--c-border) !important; }

    /* ========== 隐藏默认元素 ========== */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* ========== 导航按钮 ========== */
    .stButton > button {
        border-radius: var(--radius-sm) !important;
        font-weight: 500 !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        letter-spacing: -0.01em !important;
        outline: none !important;
        box-shadow: none !important;
    }
    .stButton > button:focus { outline: none !important; box-shadow: none !important; }
    .stButton > button:focus-visible { outline: none !important; box-shadow: none !important; }
    .stButton > button[kind="primary"] { background: var(--c-accent) !important; color: white !important; border: none !important; }
    .stButton > button[kind="primary"]:hover { background: var(--c-accent-hover) !important; box-shadow: var(--shadow-md); transform: translateY(-1px); }
    .stButton > button[kind="secondary"] { background: var(--c-surface) !important; color: var(--c-text-secondary) !important; border: 1px solid var(--c-border) !important; }
    .stButton > button[kind="secondary"]:hover { background: var(--c-accent-light) !important; color: var(--c-accent) !important; border-color: #c7d2fe !important; transform: translateY(-1px); box-shadow: 0 2px 8px rgba(79, 70, 229, 0.1); }

    /* ========== 首页卡片 ========== */
    .home-card {
        background: var(--c-surface);
        border-radius: 16px;
        padding: 36px 24px 28px;
        text-align: center;
        border: 1px solid var(--c-border);
        box-shadow: var(--shadow-xs);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    .home-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--card-accent, #4f46e5), var(--card-accent-end, #7c3aed));
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    .home-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-lg);
        border-color: transparent;
    }
    .home-card:hover::before { opacity: 1; }
    .home-card-icon {
        width: 52px;
        height: 52px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 18px;
        transition: transform 0.3s ease;
    }
    .home-card:hover .home-card-icon { transform: scale(1.05); }
    .home-card-title {
        font-size: 1rem;
        font-weight: 600;
        color: var(--c-text-primary);
        margin-bottom: 6px;
        letter-spacing: -0.01em;
    }
    .home-card-desc {
        font-size: 0.82rem;
        color: var(--c-text-tertiary);
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)

# ==================== 页面状态管理 ====================
if "page" not in st.session_state:
    st.session_state.page = "home"

# 导航项配置
nav_config = {
    "home": {"label": "首页", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>'},
    "protocol": {"label": "协议", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12.55a11 11 0 0 1 14.08 0"></path><path d="M1.42 9a16 16 0 0 1 21.16 0"></path><path d="M8.53 16.11a6 6 0 0 1 6.95 0"></path><circle cx="12" cy="20" r="1"></circle></svg>'},
    "code": {"label": "代码", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>'},
    "search": {"label": "检索", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>'},
    "word": {"label": "Word", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>'},
    "writing": {"label": "写作", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19l7-7 3 3-7 7-3-3z"></path><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"></path><circle cx="11" cy="11" r="2"></circle></svg>'},
    "file": {"label": "文件", "icon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path></svg>'},
}

# 读取当前页面
page = st.session_state.page

# Hero 区域（全站顶部）
st.markdown("""
<div style="background: linear-gradient(135deg, #1e1b4b 0%, #312e81 40%, #4338ca 100%);
            border-radius: 20px; padding: 48px 40px; margin-bottom: 24px;
            position: relative; overflow: hidden;">
    <div style="position: absolute; top: -40%; right: -10%; width: 400px; height: 400px;
                background: radial-gradient(circle, rgba(129,140,248,0.15) 0%, transparent 70%); border-radius: 50%;"></div>
    <div style="position: absolute; bottom: -30%; left: 20%; width: 300px; height: 300px;
                background: radial-gradient(circle, rgba(167,139,250,0.1) 0%, transparent 70%); border-radius: 50%;"></div>
    <div style="position: relative; z-index: 1;">
        <div style="font-size: 2.2rem; font-weight: 800; color: white; letter-spacing: -0.03em; line-height: 1.2; margin-bottom: 12px;">
            IoT 科研工作流
        </div>
        <div style="font-size: 1.05rem; color: rgba(255,255,255,0.7); font-weight: 400; max-width: 500px; line-height: 1.6;">
            从协议选型到论文撰写，一站式完成你的物联网毕业设计
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 导航按钮
nav_cols = st.columns(7)
for i, (key, config) in enumerate(nav_config.items()):
    with nav_cols[i]:
        button_type = "primary" if page == key else "secondary"
        if st.button(config["label"], key=f"nav_{key}", use_container_width=True, type=button_type):
            st.session_state.page = key
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

# 重新读取page（确保导航按钮的点击生效）
page = st.session_state.page

# ==================== 首页 ====================
if page == "home":
    # 功能模块标题
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 20px;">
        <div style="font-size: 1.1rem; font-weight: 600; color: #0f172a; letter-spacing: -0.01em;">功能模块</div>
        <div style="flex: 1; height: 1px; background: linear-gradient(90deg, #e2e8f0, transparent);"></div>
    </div>
    """, unsafe_allow_html=True)

    # 功能卡片 - 第一行
    cards_row1 = [
        {"icon": "M5 12.55a11 11 0 0 1 14.08 0|M1.42 9a16 16 0 0 1 21.16 0|M8.53 16.11a6 6 0 0 1 6.95 0|M12 20.01 12.01 20", "color": "#0ea5e9", "bg": "linear-gradient(135deg, #e0f2fe, #bae6fd)", "title": "协议对比", "desc": "选择最适合的IoT通信协议", "page": "protocol", "key": "go_protocol"},
        {"icon": "M16 18 22 12 16 6|M8 6 2 12 8 18", "color": "#8b5cf6", "bg": "linear-gradient(135deg, #ede9fe, #ddd6fe)", "title": "代码生成", "desc": "自动生成嵌入式代码", "page": "code", "key": "go_code"},
        {"icon": "M11 3a8 8 0 1 0 0 16 8 8 0 0 0 0-16zM21 21l-4.35-4.35", "color": "#059669", "bg": "linear-gradient(135deg, #dcfce7, #bbf7d0)", "title": "论文检索", "desc": "多数据库搜索学术论文", "page": "search", "key": "go_search"},
    ]

    col1, col2, col3 = st.columns(3)
    for col, card in zip([col1, col2, col3], cards_row1):
        with col:
            st.markdown(f"""
            <div class="home-card" style="--card-accent: {card['color']}; --card-accent-end: {card['color']};">
                <div class="home-card-icon" style="background: {card['bg']};">
                    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{card['color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="{card['icon']}"></path>
                    </svg>
                </div>
                <div class="home-card-title">{card['title']}</div>
                <div class="home-card-desc">{card['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("进入", key=card["key"], use_container_width=True):
                st.session_state.page = card["page"]
                st.rerun()

    # 功能卡片 - 第二行
    cards_row2 = [
        {"icon": "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z|M14 2v6h6|M16 13H8|M16 17H8", "color": "#d97706", "bg": "linear-gradient(135deg, #fef3c7, #fde68a)", "title": "Word排版", "desc": "自动生成格式化文档", "page": "word", "key": "go_word"},
        {"icon": "M12 19l7-7 3 3-7 7-3-3z|M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z|M11 11 2 2", "color": "#e11d48", "bg": "linear-gradient(135deg, #fce7f3, #fbcfe8)", "title": "写作指导", "desc": "论文结构与术语翻译", "page": "writing", "key": "go_writing"},
        {"icon": "M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z", "color": "#64748b", "bg": "linear-gradient(135deg, #f1f5f9, #e2e8f0)", "title": "文件管理", "desc": "管理搜索结果与文件", "page": "file", "key": "go_file"},
    ]

    col1, col2, col3 = st.columns(3)
    for col, card in zip([col1, col2, col3], cards_row2):
        with col:
            st.markdown(f"""
            <div class="home-card" style="--card-accent: {card['color']}; --card-accent-end: {card['color']};">
                <div class="home-card-icon" style="background: {card['bg']};">
                    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{card['color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="{card['icon']}"></path>
                    </svg>
                </div>
                <div class="home-card-title">{card['title']}</div>
                <div class="home-card-desc">{card['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("进入", key=card["key"], use_container_width=True):
                st.session_state.page = card["page"]
                st.rerun()


# ==================== IoT协议对比 ====================
elif page == "protocol":
    # 返回按钮
    if st.button("← 返回首页", key="back_protocol"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('wifi', 28)} IoT协议对比工具", unsafe_allow_html=True)
    st.markdown("### 帮助你选择最适合的物联网通信协议")

    # 协议数据
    protocols = {
        "MQTT": {
            "全称": "Message Queuing Telemetry Transport",
            "类型": "发布/订阅",
            "传输层": "TCP",
            "开销": "极小（2字节头）",
            "延迟": "低",
            "功耗": "低",
            "可靠性": "高（QoS 0/1/2）",
            "安全性": "TLS/SSL",
            "适用场景": "传感器数据上报、设备控制、实时通信",
            "优点": ["轻量级", "支持QoS", "支持遗嘱消息", "生态完善"],
            "缺点": ["需要Broker", "不支持广播", "TCP开销"],
            "适合": ["智能家居", "工业监控", "车联网"],
            "不适合": ["超低功耗设备", "UDP环境"],
            "score": {"延迟": 85, "功耗": 80, "可靠性": 95, "安全性": 90, "易用性": 85}
        },
        "CoAP": {
            "全称": "Constrained Application Protocol",
            "类型": "请求/响应",
            "传输层": "UDP",
            "开销": "极小（4字节头）",
            "延迟": "极低",
            "功耗": "极低",
            "可靠性": "中（可选确认）",
            "安全性": "DTLS",
            "适用场景": "资源受限设备、低功耗网络",
            "优点": ["超轻量", "支持观察模式", "支持组播", "RESTful"],
            "缺点": ["UDP不可靠", "生态较小", "DTLS复杂"],
            "适合": ["无线传感器网络", "NB-IoT", "LoRaWAN"],
            "不适合": ["高可靠性要求", "复杂应用"],
            "score": {"延迟": 95, "功耗": 95, "可靠性": 70, "安全性": 80, "易用性": 70}
        },
        "HTTP": {
            "全称": "HyperText Transfer Protocol",
            "类型": "请求/响应",
            "传输层": "TCP",
            "开销": "大（数百字节头）",
            "延迟": "中",
            "功耗": "高",
            "可靠性": "高",
            "安全性": "TLS/SSL",
            "适用场景": "Web应用、云服务对接",
            "优点": ["通用性强", "工具丰富", "易于开发"],
            "缺点": ["开销大", "功耗高", "不适合受限设备"],
            "适合": ["云端API", "Web Dashboard", "非实时应用"],
            "不适合": ["低功耗设备", "实时通信"],
            "score": {"延迟": 60, "功耗": 40, "可靠性": 95, "安全性": 95, "易用性": 95}
        },
        "WebSocket": {
            "全称": "WebSocket",
            "类型": "全双工",
            "传输层": "TCP",
            "开销": "中（2-14字节帧头）",
            "延迟": "极低",
            "功耗": "中",
            "可靠性": "高",
            "安全性": "WSS（TLS）",
            "适用场景": "实时双向通信、在线游戏",
            "优点": ["全双工", "低延迟", "支持二进制"],
            "缺点": ["长连接占用资源", "不适合受限设备"],
            "适合": ["实时监控", "在线协作", "游戏"],
            "不适合": ["低功耗设备", "受限网络"],
            "score": {"延迟": 95, "功耗": 60, "可靠性": 90, "安全性": 90, "易用性": 80}
        },
        "LoRa": {
            "全称": "Long Range",
            "类型": "私有协议",
            "传输层": "LoRa PHY",
            "开销": "小",
            "延迟": "高",
            "功耗": "极低",
            "可靠性": "中",
            "安全性": "AES-128",
            "适用场景": "远距离、低功耗、低速率场景",
            "优点": ["超远距离（15km+）", "超低功耗", "免费频段"],
            "缺点": ["速率极低", "延迟高", "不支持下行频繁"],
            "适合": ["农业监测", "环境监测", "资产追踪"],
            "不适合": ["实时控制", "大数据传输"],
            "score": {"延迟": 30, "功耗": 98, "可靠性": 75, "安全性": 80, "易用性": 60}
        },
        "NB-IoT": {
            "全称": "Narrowband IoT",
            "类型": "蜂窝网络",
            "传输层": "UDP/TCP",
            "开销": "中",
            "延迟": "中高",
            "功耗": "低",
            "可靠性": "高",
            "安全性": "运营商级",
            "适用场景": "广域覆盖、深覆盖场景",
            "优点": ["运营商网络", "深覆盖", "大连接数"],
            "缺点": ["需要SIM卡", "有流量费", "速率有限"],
            "适合": ["智能抄表", "停车监测", "资产追踪"],
            "不适合": ["高带宽应用", "频繁通信"],
            "score": {"延迟": 50, "功耗": 85, "可靠性": 90, "安全性": 95, "易用性": 75}
        }
    }

    # 页面布局
    tab1, tab2 = st.tabs(["协议对比", "场景推荐"])

    with tab1:
        st.markdown(f"### {icon('chart',20)} 协议详细对比", unsafe_allow_html=True)

        # 选择要对比的协议
        selected_protocols = st.multiselect(
            "选择要对比的协议（最多4个）",
            list(protocols.keys()),
            default=["MQTT", "CoAP", "HTTP"],
            max_selections=4
        )

        if selected_protocols:
            # 创建对比表格
            comparison_data = []
            for proto_name in selected_protocols:
                proto = protocols[proto_name]
                comparison_data.append({
                    "属性": proto_name,
                    "全称": proto["全称"],
                    "类型": proto["类型"],
                    "传输层": proto["传输层"],
                    "开销": proto["开销"],
                    "延迟": proto["延迟"],
                    "功耗": proto["功耗"],
                    "可靠性": proto["可靠性"],
                    "安全性": proto["安全性"]
                })

            import pandas as pd
            df = pd.DataFrame(comparison_data)
            st.dataframe(df, use_container_width=True, hide_index=True)

            # 各协议详细信息
            for proto_name in selected_protocols:
                proto = protocols[proto_name]
                with st.expander(f"{proto_name} 详细信息"):
                    pros = "".join([f'<div style="padding: 6px 0; color: #334155; font-size: 0.9rem;">✅ {p}</div>' for p in proto['优点']])
                    cons = "".join([f'<div style="padding: 6px 0; color: #334155; font-size: 0.9rem;">❌ {c}</div>' for c in proto['缺点']])
                    suitable = "".join([f'<div style="padding: 6px 0; color: #334155; font-size: 0.9rem;">🎯 {s}</div>' for s in proto['适合']])
                    unsuitable = "".join([f'<div style="padding: 6px 0; color: #334155; font-size: 0.9rem;">⚠️ {u}</div>' for u in proto['不适合']])

                    st.markdown(f"""
                    <div style="background: #f8fafc; border-radius: 12px; padding: 24px; border: 1px solid #e2e8f0; margin-bottom: 16px;">
                        <div style="font-size: 0.8rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">适用场景</div>
                        <div style="font-size: 0.95rem; color: #1e293b; line-height: 1.6;">{proto['适用场景']}</div>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
                        <div style="background: #f0fdf4; border-radius: 12px; padding: 20px; border: 1px solid #bbf7d0;">
                            <div style="font-size: 0.8rem; font-weight: 600; color: #16a34a; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">优点</div>
                            {pros}
                        </div>
                        <div style="background: #fef2f2; border-radius: 12px; padding: 20px; border: 1px solid #fecaca;">
                            <div style="font-size: 0.8rem; font-weight: 600; color: #dc2626; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">缺点</div>
                            {cons}
                        </div>
                        <div style="background: #eff6ff; border-radius: 12px; padding: 20px; border: 1px solid #bfdbfe;">
                            <div style="font-size: 0.8rem; font-weight: 600; color: #2563eb; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">适合场景</div>
                            {suitable}
                        </div>
                        <div style="background: #fffbeb; border-radius: 12px; padding: 20px; border: 1px solid #fde68a;">
                            <div style="font-size: 0.8rem; font-weight: 600; color: #d97706; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">不适合场景</div>
                            {unsuitable}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

    with tab2:
        st.markdown("### 🎯 根据应用场景选择协议")

        scenario = st.selectbox("选择你的应用场景", [
            "智能家居",
            "工业监控",
            "农业物联网",
            "车联网",
            "智慧城市",
            "远程监测",
            "实时控制",
            "数据采集"
        ])

        recommendations = {
            "智能家居": {
                "首选": "MQTT",
                "备选": ["CoAP", "Zigbee"],
                "原因": "MQTT生态完善，主流智能家居平台（HomeAssistant、阿里云IoT）都支持",
                "典型应用": "智能灯泡、温湿度传感器、智能插座"
            },
            "工业监控": {
                "首选": "MQTT",
                "备选": ["OPC UA", "Modbus"],
                "原因": "MQTT支持QoS，保证数据可靠传输；OPC UA适合工业场景",
                "典型应用": "设备状态监控、生产数据采集、告警推送"
            },
            "农业物联网": {
                "首选": "LoRa + MQTT",
                "备选": ["NB-IoT", "CoAP"],
                "原因": "LoRa覆盖广、功耗低；MQTT负责云端通信",
                "典型应用": "土壤湿度监测、气象站、灌溉控制"
            },
            "车联网": {
                "首选": "MQTT",
                "备选": ["CoAP", "DDS"],
                "原因": "MQTT支持移动端，适合车辆频繁切换网络",
                "典型应用": "车辆定位、OBD数据、远程控制"
            },
            "智慧城市": {
                "首选": "NB-IoT + MQTT",
                "备选": ["LoRa", "4G/5G"],
                "原因": "NB-IoT覆盖广、大连接；适合城市级部署",
                "典型应用": "智能路灯、环境监测、垃圾桶监测"
            },
            "远程监测": {
                "首选": "LoRa + MQTT",
                "备选": ["NB-IoT"],
                "原因": "LoRa远距离、超低功耗；适合偏远地区",
                "典型应用": "水库监测、森林防火、地质灾害预警"
            },
            "实时控制": {
                "首选": "WebSocket",
                "备选": ["MQTT (QoS 0)", "UDP"],
                "原因": "WebSocket全双工、低延迟；适合实时交互",
                "典型应用": "远程游戏、实时操控、在线协作"
            },
            "数据采集": {
                "首选": "MQTT",
                "备选": ["CoAP", "HTTP"],
                "原因": "MQTT支持批量上报，QoS保证数据不丢失",
                "典型应用": "传感器历史数据、日志收集、统计分析"
            }
        }

        rec = recommendations[scenario]

        apps_html = "".join([f'<div style="padding: 8px 12px; background: #f8fafc; border-radius: 8px; margin-bottom: 6px; font-size: 0.9rem; color: #334155; border: 1px solid #f1f5f9;">{a}</div>' for a in rec['典型应用'].split('、')])

        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #eef2ff, #e0e7ff); padding: 24px; border-radius: 14px; margin-bottom: 20px; border: 1px solid #c7d2fe;">
            <div style="font-size: 0.8rem; font-weight: 600; color: #6366f1; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">推荐方案</div>
            <div style="font-size: 1.5rem; font-weight: 700; color: #1e293b; letter-spacing: -0.02em;">{rec['首选']}</div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
            <div style="background: #f0fdf4; border-radius: 12px; padding: 20px; border: 1px solid #bbf7d0;">
                <div style="font-size: 0.8rem; font-weight: 600; color: #16a34a; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">选择原因</div>
                <div style="font-size: 0.95rem; color: #334155; line-height: 1.6; margin-bottom: 16px;">{rec['原因']}</div>
                <div style="padding-top: 12px; border-top: 1px solid #bbf7d0;">
                    <div style="font-size: 0.8rem; font-weight: 600; color: #16a34a; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px;">备选方案</div>
                    <div style="font-size: 0.95rem; color: #334155;">{', '.join(rec['备选'])}</div>
                </div>
            </div>
            <div style="background: #eff6ff; border-radius: 12px; padding: 20px; border: 1px solid #bfdbfe;">
                <div style="font-size: 0.8rem; font-weight: 600; color: #2563eb; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 10px;">典型应用</div>
                {apps_html}
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==================== 嵌入式代码生成 ====================
elif page == "code":
    # 返回按钮
    if st.button("← 返回首页", key="back_code"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('cpu', 28)} 嵌入式代码生成", unsafe_allow_html=True)
    st.markdown("### 无需手写代码，选择配置自动生成！")

    # 步骤1：选择平台
    st.markdown(f"### {icon('tag',16)} 第1步：选择开发板", unsafe_allow_html=True)

    platform = st.session_state.get("platform", "ESP32")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("Arduino Uno", use_container_width=True, type="primary" if platform == "Arduino" else "secondary"):
            st.session_state.platform = "Arduino"
            st.rerun()
    with col2:
        if st.button("ESP32", use_container_width=True, type="primary" if platform == "ESP32" else "secondary"):
            st.session_state.platform = "ESP32"
            st.rerun()
    with col3:
        if st.button("STM32", use_container_width=True, type="primary" if platform == "STM32" else "secondary"):
            st.session_state.platform = "STM32"
            st.rerun()
    with col4:
        if st.button("ESP8266", use_container_width=True, type="primary" if platform == "ESP8266" else "secondary"):
            st.session_state.platform = "ESP8266"
            st.rerun()

    st.info(f"当前选择：**{platform}**")

    # 选择功能
    st.markdown(f"### {icon('tag',16)} 第2步：选择要做什么", unsafe_allow_html=True)

    func = st.session_state.get("func", "sensor")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("读取传感器", use_container_width=True, type="primary" if func == "sensor" else "secondary"):
            st.session_state.func = "sensor"
            st.rerun()
    with col2:
        if st.button("连网上传数据", use_container_width=True, type="primary" if func == "mqtt" else "secondary"):
            st.session_state.func = "mqtt"
            st.rerun()
    with col3:
        if st.button("控制设备", use_container_width=True, type="primary" if func == "actuator" else "secondary"):
            st.session_state.func = "actuator"
            st.rerun()

    # CSS控制三个区块的显示/隐藏
    st.markdown(f"""
    <style>
    .st-key-sensor-section  {{ display: {'block' if func=='sensor'  else 'none'} !important; }}
    .st-key-mqtt-section    {{ display: {'block' if func=='mqtt'    else 'none'} !important; }}
    .st-key-actuator-section{{ display: {'block' if func=='actuator' else 'none'} !important; }}
    </style>
    """, unsafe_allow_html=True)

    # 区块1: 传感器 - 始终渲染，用CSS控制显示
    with st.container(key="sensor-section"):
        st.markdown("### 选择传感器")

        sensor = st.selectbox("传感器类型", [
            "DHT11 温湿度传感器",
            "DHT22 温湿度传感器",
            "BH1750 光照传感器",
            "MQ-2 烟雾传感器",
            "HC-SR04 超声波传感器",
            "MPU6050 六轴传感器",
            "BMP280 气压传感器",
            "GPS NEO-6M 模块",
            "土壤湿度传感器",
            "火焰传感器"
        ])

        # 引脚配置
        st.markdown(f"### {icon('tag',16)} 第3步：配置引脚", unsafe_allow_html=True)

        # 接线说明
        st.markdown(f"#### {icon('link',16)} 接线说明", unsafe_allow_html=True)
        if "DHT" in sensor:
            st.markdown("""
            | 传感器引脚 | 开发板引脚 |
            |------------|------------|
            | VCC | 5V |
            | GND | GND |
            | DATA | GPIO2 |
            """)
        elif "BH1750" in sensor or "MPU6050" in sensor or "BMP280" in sensor:
            st.markdown("""
            | 传感器引脚 | 开发板引脚 |
            |------------|------------|
            | VCC | 3.3V |
            | GND | GND |
            | SDA | GPIO21 |
            | SCL | GPIO22 |
            """)
        elif "HC-SR04" in sensor:
            st.markdown("""
            | 传感器引脚 | 开发板引脚 |
            |------------|------------|
            | VCC | 5V |
            | GND | GND |
            | Trig | GPIO9 |
            | Echo | GPIO10 |
            """)

        if "DHT" in sensor:
            pin = st.number_input("数据引脚", min_value=0, max_value=39, value=2)
            delay_time = st.number_input("读取间隔(毫秒)", min_value=100, max_value=60000, value=2000)
        elif "HC-SR04" in sensor:
            trig_pin = st.number_input("Trig引脚", min_value=0, max_value=39, value=9)
            echo_pin = st.number_input("Echo引脚", min_value=0, max_value=39, value=10)
        elif "I2C" in sensor or "BH1750" in sensor or "MPU6050" in sensor or "BMP280" in sensor:
            st.info("使用I2C通信：SDA=GPIO21, SCL=GPIO22")
        else:
            pin = st.number_input("模拟引脚", min_value=0, max_value=39, value=34)

        if st.button("生成代码", type="primary", use_container_width=True):
            code = ""

            if platform == "Arduino":
                if "DHT11" in sensor:
                    code = '''#include <DHT.h>

#define DHT_PIN 2
#define DHT_TYPE DHT11

DHT dht(DHT_PIN, DHT_TYPE);

void setup() {
    Serial.begin(9600);
    dht.begin();
    Serial.println("DHT11 温湿度传感器初始化完成");
}

void loop() {
    float humidity = dht.readHumidity();
    float temperature = dht.readTemperature();

    if (isnan(humidity) || isnan(temperature)) {
        Serial.println("读取DHT11失败!");
        return;
    }

    Serial.print("温度: ");
    Serial.print(temperature);
    Serial.print(" °C  |  湿度: ");
    Serial.print(humidity);
    Serial.println(" %");

    delay(''' + str(delay_time) + ''');
}'''
                elif "MQ-2" in sensor:
                    code = '''#define MQ2_PIN A0

void setup() {
    Serial.begin(9600);
    pinMode(MQ2_PIN, INPUT);
    Serial.println("MQ-2 烟雾传感器初始化完成");
}

void loop() {
    int smokeValue = analogRead(MQ2_PIN);
    float voltage = smokeValue * (5.0 / 1023.0);

    Serial.print("烟雾值: ");
    Serial.print(smokeValue);
    Serial.print("  |  电压: ");
    Serial.print(voltage);
    Serial.println("V");

    if (smokeValue > 500) {
        Serial.println("⚠️ 警告：烟雾浓度过高!");
    }

    delay(1000);
}'''
                elif "HC-SR04" in sensor:
                    code = f'''#define TRIG_PIN {trig_pin}
#define ECHO_PIN {echo_pin}

void setup() {{
    Serial.begin(9600);
    pinMode(TRIG_PIN, OUTPUT);
    pinMode(ECHO_PIN, INPUT);
    Serial.println("HC-SR04 超声波传感器初始化完成");
}}

void loop() {{
    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_PIN, LOW);

    long duration = pulseIn(ECHO_PIN, HIGH);
    float distance = duration * 0.034 / 2;

    Serial.print("距离: ");
    Serial.print(distance);
    Serial.println(" cm");

    delay(500);
}}'''
                elif "BH1750" in sensor:
                    code = '''#include <Wire.h>
#include <BH1750.h>

BH1750 lightMeter;

void setup() {
    Serial.begin(9600);
    Wire.begin();
    lightMeter.begin();
    Serial.println("BH1750 光照传感器初始化完成");
}

void loop() {
    float lux = lightMeter.readLightLevel();

    Serial.print("光照强度: ");
    Serial.print(lux);
    Serial.println(" lx");

    delay(1000);
}'''
            else:  # ESP32
                if "DHT" in sensor:
                    sensor_type = "DHT11" if "DHT11" in sensor else "DHT22"
                    code = f'''#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

// WiFi配置
const char* ssid = "你的WiFi名称";
const char* password = "你的WiFi密码";

// MQTT配置
const char* mqtt_server = "broker.emqx.io";
const int mqtt_port = 1883;
const char* pub_topic = "esp32/sensor/data";

// DHT配置
#define DHT_PIN {pin}
#define DHT_TYPE DHT_{"11" if "11" in sensor else "22"}

WiFiClient espClient;
PubSubClient client(espClient);
DHT dht(DHT_PIN, DHT_TYPE);

void setup_wifi() {{
    delay(10);
    Serial.println("连接WiFi...");
    WiFi.begin(ssid, password);
    while (WiFi.status() != WL_CONNECTED) {{
        delay(500);
        Serial.print(".");
    }}
    Serial.println("\\nWiFi已连接");
}}

void reconnect() {{
    while (!client.connected()) {{
        Serial.print("连接MQTT...");
        if (client.connect("ESP32Client")) {{
            Serial.println("已连接!");
        }} else {{
            delay(5000);
        }}
    }}
}}

void setup() {{
    Serial.begin(115200);
    dht.begin();
    setup_wifi();
    client.setServer(mqtt_server, mqtt_port);
}}

void loop() {{
    if (!client.connected()) {{
        reconnect();
    }}
    client.loop();

    float h = dht.readHumidity();
    float t = dht.readTemperature();

    if (isnan(h) || isnan(t)) {{
        Serial.println("读取DHT失败!");
        return;
    }}

    String payload = "{{\\"temperature\\":" + String(t) + ",\\"humidity\\":" + String(h) + "}}";

    Serial.print("发送: ");
    Serial.println(payload);

    client.publish(pub_topic, payload.c_str());

    delay({delay_time});
}}'''
                elif "MQ-2" in sensor:
                    code = f'''#include <WiFi.h>
#include <PubSubClient.h>

const char* ssid = "你的WiFi名称";
const char* password = "你的WiFi密码";
const char* mqtt_server = "broker.emqx.io";

#define MQ2_PIN 34

WiFiClient espClient;
PubSubClient client(espClient);

void setup_wifi() {{
    delay(10);
    WiFi.begin(ssid, password);
    while (WiFi.status() != WL_CONNECTED) {{
        delay(500);
    }}
}}

void reconnect() {{
    while (!client.connected()) {{
        if (client.connect("ESP32Client")) {{
        }} else {{
            delay(5000);
        }}
    }}
}}

void setup() {{
    Serial.begin(115200);
    setup_wifi();
    client.setServer(mqtt_server, 1883);
    pinMode(MQ2_PIN, INPUT);
}}

void loop() {{
    if (!client.connected()) reconnect();
    client.loop();

    int smokeValue = analogRead(MQ2_PIN);

    String payload = "{{\\"smoke\\":" + String(smokeValue) + "}}";
    client.publish("esp32/smoke", payload.c_str());

    Serial.print("烟雾值: ");
    Serial.println(smokeValue);

    delay(1000);
}}'''

            if code:
                st.code(code, language="cpp")
                st.download_button(
                    "下载代码",
                    "text/plain",
                    use_container_width=True
                )

    # 区块2: 物联网通信 - 始终渲染，用CSS控制显示
    with st.container(key="mqtt-section"):
        st.markdown("### 选择通信协议")

        protocol = st.selectbox("通信协议", ["MQTT", "HTTP GET/POST", "TCP Socket", "UDP"])

        if protocol == "MQTT":
            st.markdown(f"#### {icon('settings',16)} MQTT 配置", unsafe_allow_html=True)
            broker = st.text_input("Broker地址", "broker.emqx.io")
            port = st.number_input("端口", value=1883)
            topic_pub = st.text_input("发布主题", "iot/sensor/data")
            topic_sub = st.text_input("订阅主题", "iot/device/cmd")

            if st.button("生成MQTT代码", type="primary", use_container_width=True):
                code = f'''#include <WiFi.h>
#include <PubSubClient.h>

// WiFi配置
const char* ssid = "你的WiFi名称";
const char* password = "你的WiFi密码";

// MQTT配置
const char* mqtt_server = "{broker}";
const int mqtt_port = {port};
const char* pub_topic = "{topic_pub}";
const char* sub_topic = "{topic_sub}";

WiFiClient espClient;
PubSubClient client(espClient);

// MQTT回调函数
void callback(char* topic, byte* payload, unsigned int length) {{
    Serial.print("收到消息 [");
    Serial.print(topic);
    Serial.print("]: ");
    for (int i = 0; i < length; i++) {{
        Serial.print((char)payload[i]);
    }}
    Serial.println();
}}

void setup_wifi() {{
    delay(10);
    Serial.println("连接WiFi...");
    WiFi.begin(ssid, password);
    while (WiFi.status() != WL_CONNECTED) {{
        delay(500);
        Serial.print(".");
    }}
    Serial.println("\\nWiFi已连接");
    Serial.println(WiFi.localIP());
}}

void reconnect() {{
    while (!client.connected()) {{
        Serial.print("连接MQTT...");
        if (client.connect("ESP32Client")) {{
            Serial.println("已连接!");
            client.subscribe(sub_topic);
        }} else {{
            Serial.print("失败, rc=");
            Serial.print(client.state());
            Serial.println(" 5秒后重试");
            delay(5000);
        }}
    }}
}}

void setup() {{
    Serial.begin(115200);
    setup_wifi();
    client.setServer(mqtt_server, mqtt_port);
    client.setCallback(callback);
}}

void loop() {{
    if (!client.connected()) {{
        reconnect();
    }}
    client.loop();

    // 示例：发布数据
    String payload = "{{\\"status\\":\\"online\\",\\"rssi\\":" + String(WiFi.RSSI()) + "}}";
    client.publish(pub_topic, payload.c_str());

    delay(5000);
}}'''
                st.code(code, language="cpp")
                st.download_button("下载代码", code, "mqtt_client.ino", "text/plain", use_container_width=True)

        elif protocol == "HTTP GET/POST":
            st.markdown(f"#### {icon('settings',16)} HTTP 配置", unsafe_allow_html=True)
            server_url = st.text_input("服务器URL", "http://api.example.com/data")

            if st.button("生成HTTP代码", type="primary", use_container_width=True):
                code = f'''#include <WiFi.h>
#include <HTTPClient.h>

const char* ssid = "你的WiFi名称";
const char* password = "你的WiFi密码";
const char* serverUrl = "{server_url}";

void setup_wifi() {{
    delay(10);
    WiFi.begin(ssid, password);
    while (WiFi.status() != WL_CONNECTED) {{
        delay(500);
    }}
}}

void setup() {{
    Serial.begin(115200);
    setup_wifi();
}}

void loop() {{
    if (WiFi.status() == WL_CONNECTED) {{
        HTTPClient http;

        http.begin(serverUrl);
        http.addHeader("Content-Type", "application/json");

        String jsonData = "{{\\"device\\":\\"esp32\\",\\"value\\":42}}";

        int httpResponseCode = http.POST(jsonData);

        if (httpResponseCode > 0) {{
            String response = http.getString();
            Serial.println(httpResponseCode);
            Serial.println(response);
        }} else {{
            Serial.print("错误: ");
            Serial.println(httpResponseCode);
        }}

        http.end();
    }}

    delay(10000);
}}'''
                st.code(code, language="cpp")
                st.download_button("下载代码", code, "http_client.ino", "text/plain", use_container_width=True)

    # 区块3: 执行器控制 - 始终渲染，用CSS控制显示
    with st.container(key="actuator-section"):
        st.markdown(f"### {icon('zap',20)} 控制设备", unsafe_allow_html=True)

        st.markdown("### 选择执行器")

        actuator = st.selectbox("执行器类型", [
            "继电器控制",
            "LED闪烁",
            "舵机控制",
            "蜂鸣器",
            "RGB LED",
            "步进电机"
        ])

        actuator_pin = st.number_input("控制引脚", min_value=0, max_value=39, value=2)

        if st.button("生成控制代码", type="primary", use_container_width=True):
            if actuator == "继电器控制":
                code = f'''#define RELAY_PIN {actuator_pin}

void setup() {{
    Serial.begin(9600);
    pinMode(RELAY_PIN, OUTPUT);
    digitalWrite(RELAY_PIN, LOW);
    Serial.println("继电器控制就绪");
}}

void loop() {{
    // 开启继电器
    Serial.println("继电器: ON");
    digitalWrite(RELAY_PIN, HIGH);
    delay(3000);

    // 关闭继电器
    Serial.println("继电器: OFF");
    digitalWrite(RELAY_PIN, LOW);
    delay(3000);
}}'''
            elif actuator == "LED闪烁":
                code = f'''#define LED_PIN {actuator_pin}

void setup() {{
    Serial.begin(9600);
    pinMode(LED_PIN, OUTPUT);
    Serial.println("LED闪烁示例");
}}

void loop() {{
    digitalWrite(LED_PIN, HIGH);
    Serial.println("LED: ON");
    delay(1000);

    digitalWrite(LED_PIN, LOW);
    Serial.println("LED: OFF");
    delay(1000);
}}'''
            elif actuator == "舵机控制":
                code = f'''#include <Servo.h>

#define SERVO_PIN {actuator_pin}

Servo myServo;

void setup() {{
    Serial.begin(9600);
    myServo.attach(SERVO_PIN);
    Serial.println("舵机控制就绪");
}}

void loop() {{
    // 0度
    myServo.write(0);
    Serial.println("角度: 0°");
    delay(1000);

    // 90度
    myServo.write(90);
    Serial.println("角度: 90°");
    delay(1000);

    // 180度
    myServo.write(180);
    Serial.println("角度: 180°");
    delay(1000);
}}'''
            elif actuator == "蜂鸣器":
                code = f'''#define BUZZER_PIN {actuator_pin}

void setup() {{
    Serial.begin(9600);
    pinMode(BUZZER_PIN, OUTPUT);
    Serial.println("蜂鸣器就绪");
}}

void beep(int frequency, int duration) {{
    for (int i = 0; i < duration * 1000L / (frequency * 2); i++) {{
        digitalWrite(BUZZER_PIN, HIGH);
        delayMicroseconds(1000000 / frequency / 2);
        digitalWrite(BUZZER_PIN, LOW);
        delayMicroseconds(1000000 / frequency / 2);
    }}
}}

void loop() {{
    // 警报音
    beep(1000, 200);
    delay(100);
    beep(1500, 200);
    delay(100);
    beep(2000, 200);
    delay(500);
}}'''
            elif actuator == "RGB LED":
                red_pin = st.number_input("红色引脚", min_value=0, max_value=39, value=16)
                green_pin = st.number_input("绿色引脚", min_value=0, max_value=39, value=17)
                blue_pin = st.number_input("蓝色引脚", min_value=0, max_value=39, value=18)
                code = f'''#define RED_PIN {red_pin}
#define GREEN_PIN {green_pin}
#define BLUE_PIN {blue_pin}

void setup() {{
    Serial.begin(9600);
    pinMode(RED_PIN, OUTPUT);
    pinMode(GREEN_PIN, OUTPUT);
    pinMode(BLUE_PIN, OUTPUT);
    Serial.println("RGB LED就绪");
}}

void setColor(int r, int g, int b) {{
    analogWrite(RED_PIN, r);
    analogWrite(GREEN_PIN, g);
    analogWrite(BLUE_PIN, b);
}}

void loop() {{
    // 红色
    setColor(255, 0, 0);
    Serial.println("颜色: 红色");
    delay(1000);

    // 绿色
    setColor(0, 255, 0);
    Serial.println("颜色: 绿色");
    delay(1000);

    // 蓝色
    setColor(0, 0, 255);
    Serial.println("颜色: 蓝色");
    delay(1000);

    // 白色
    setColor(255, 255, 255);
    Serial.println("颜色: 白色");
    delay(1000);
}}'''

            if code:
                st.code(code, language="cpp")
                st.download_button(
                    "下载代码",
                    code,
                    f"{actuator.replace(' ', '_')}.ino",
                    "text/plain",
                    use_container_width=True
                )

# ==================== 论文检索 ====================
elif page == "search":
    # 返回按钮
    if st.button("← 返回首页", key="back_search"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('search', 28)} 论文检索", unsafe_allow_html=True)
    st.markdown("从多个学术数据库搜索论文")

    # 搜索选项 - 使用卡片式布局
    st.markdown("""
    <style>
        /* 搜索区域卡片 */
        .search-card {
            background: #ffffff;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            margin-bottom: 20px;
        }
        /* 对齐表单元素高度 */
        .stTextInput > div > div > input {
            height: 44px;
        }
        .stSelectbox > div > div > div {
            height: 44px;
        }
    </style>
    """, unsafe_allow_html=True)

    # 搜索选项
    col1, col2, col3 = st.columns([5, 3, 2])

    with col1:
        query = st.text_input("搜索关键词", "IoT", placeholder="输入关键词...")

    with col2:
        source = st.selectbox("数据源",
                             ["arXiv", "DBLP", "Semantic Scholar", "Crossref"],
                             index=0,
                             help="选择要搜索的数据库")

    with col3:
        result_count = st.selectbox("返回数量", [5, 10, 20, 50], index=0)
        max_results = result_count

    # 搜索按钮
    if st.button("开始搜索", type="primary", use_container_width=True):
        with st.spinner("正在搜索论文..."):
            try:
                results = []
                if source == "DBLP":
                    from modules.retrieval.dblp_search import DBLPSearch
                    searcher = DBLPSearch()
                    results = searcher.search(query, max_results)
                elif source == "Semantic Scholar":
                    from modules.retrieval.semantic_scholar import SemanticScholarSearch
                    searcher = SemanticScholarSearch()
                    results = searcher.search(query, max_results)
                elif source == "Crossref":
                    from modules.retrieval.crossref_search import CrossrefSearch
                    searcher = CrossrefSearch()
                    results = searcher.search(query, max_results)
                elif "arXiv" in source:
                    from modules.retrieval.arxiv_search import ArxivSearch
                    searcher = ArxivSearch()
                    results = searcher.search(query, max_results)

                if results and not (len(results) == 1 and results[0].get('title', '').startswith(('⚠️', '搜索出错', '请求过于频繁', '连接超时', '不可用'))):
                    st.session_state.search_results = results
                    st.session_state.search_query = query
                else:
                    st.session_state.search_results = []
            except Exception as e:
                st.error(f"❌ 搜索出错: {e}")
                st.session_state.search_results = []

    # 显示搜索结果（从session_state读取）
    search_results = st.session_state.get("search_results", [])
    search_query = st.session_state.get("search_query", "")

    if search_results:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); padding: 16px 20px; border-radius: 12px; margin-bottom: 20px; border: 1px solid #bbf7d0; display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 1.2rem;">✅</span>
            <span style="font-size: 0.95rem; font-weight: 500; color: #166534;">找到 {len(search_results)} 篇论文</span>
        </div>
        """, unsafe_allow_html=True)

        for i, paper in enumerate(search_results, 1):
            with st.expander(f"{i}. {paper['title'][:80]}...", expanded=(i==1)):
                paper_source = paper.get('source', source)
                abstract = paper.get('abstract') or paper.get('summary') or '暂无摘要'

                st.markdown(f"""
                <div style="margin-bottom: 16px;">
                    <div style="font-size: 1.05rem; font-weight: 600; color: #1e293b; line-height: 1.5; margin-bottom: 10px;">{paper['title']}</div>
                    <div style="font-size: 0.85rem; color: #64748b; margin-bottom: 12px;">
                        <span style="background: #f1f5f9; padding: 2px 8px; border-radius: 4px; margin-right: 6px;">{paper_source}</span>
                        {', '.join(paper.get('authors', [])[:5])}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.markdown(f"""
                    <div style="background: #f8fafc; border-radius: 10px; padding: 16px; border: 1px solid #e2e8f0; margin-bottom: 12px;">
                        <div style="font-size: 0.75rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">摘要</div>
                        <div style="font-size: 0.88rem; color: #475569; line-height: 1.7;">{abstract[:600]}{'...' if len(abstract) > 600 else ''}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    meta_items = []
                    if paper.get('journal'):
                        meta_items.append(f"期刊: {paper['journal']}")
                    if paper.get('venue'):
                        meta_items.append(f"会议: {paper['venue']}")
                    citation = paper.get('citation_count', 0)
                    if citation and citation > 0:
                        meta_items.append(f"引用: {citation}次")
                    if meta_items:
                        st.markdown(f"**{' · '.join(meta_items)}**")

                with col_b:
                    pdf_url = paper.get("pdf_url")
                    if pdf_url:
                        st.link_button("下载PDF", pdf_url, use_container_width=True)
                    abs_url = paper.get("abs_url") or paper.get("url")
                    if abs_url:
                        st.link_button("查看原文", abs_url, use_container_width=True)
                    if paper.get("doi"):
                        st.link_button("DOI", f"https://doi.org/{paper['doi']}", use_container_width=True)

        # 保存按钮
        st.markdown("---")
        if st.button("保存搜索结果", use_container_width=True):
            df = pd.DataFrame(search_results)
            os.makedirs("data/papers", exist_ok=True)
            filename = f"data/papers/{search_query.replace(' ', '_')}_results.csv"
            df.to_csv(filename, index=False, encoding="utf-8")
            st.success(f"✅ 结果已保存到 {filename}")

# ==================== Word排版 ====================
elif page == "word":
    # 返回按钮
    if st.button("← 返回首页", key="back_word"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('doc', 28)} Word排版", unsafe_allow_html=True)
    st.markdown("### 自动生成符合格式要求的Word文档，直接用于提交")

    # 格式设置
    st.markdown(f"### {icon('tag',16)} 第1步：设置格式", unsafe_allow_html=True)

    # 页边距设置
    with st.expander(f"📐 页边距设置（单位：厘米）", expanded=True):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            margin_top = st.number_input("上边距", min_value=1.0, max_value=5.0, value=2.54, step=0.1)
        with col2:
            margin_bottom = st.number_input("下边距", min_value=1.0, max_value=5.0, value=2.54, step=0.1)
        with col3:
            margin_left = st.number_input("左边距", min_value=1.0, max_value=5.0, value=3.17, step=0.1)
        with col4:
            margin_right = st.number_input("右边距", min_value=1.0, max_value=5.0, value=3.17, step=0.1)

    # 字体设置
    with st.expander(f"🔤 字体与字号设置", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            font_title = st.selectbox("标题字体", ["黑体", "宋体", "微软雅黑", "Times New Roman"], index=0)
        with col2:
            font_body = st.selectbox("正文字体", ["宋体", "黑体", "微软雅黑", "Times New Roman"], index=0)
        with col3:
            font_en = st.selectbox("英文/数字字体", ["Times New Roman", "宋体", "黑体", "Arial", "Calibri"], index=0)

        col1, col2 = st.columns(2)
        with col1:
            bold_title = st.checkbox("标题加粗", value=True)
        with col2:
            bold_body = st.checkbox("正文加粗", value=False)

        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col1:
            size_title = st.selectbox("论文标题字号", ["小二", "二号", "小三", "三号"], index=0,
                                      help="一般用小二或二号")
        with col2:
            size_chapter = st.selectbox("章节标题字号", ["三号", "小三", "四号"], index=0,
                                        help="一般用三号或小三")
        with col3:
            size_body = st.selectbox("正文字号", ["小四", "四号", "五号"], index=0,
                                     help="一般用小四")

    # 行距设置
    with st.expander(f"📏 行距与段落设置", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            line_spacing = st.selectbox("正文行距", ["1.5倍", "2倍", "固定值20磅", "固定值22磅", "固定值28磅"],
                                        index=0, help="一般用1.5倍或2倍")
        with col2:
            paragraph_spacing = st.selectbox("段落间距", ["段前0.5行", "段前1行", "段前0磅", "段后0.5行", "段后1行"],
                                             index=0, help="段前段后间距")

    # 字号映射（磅值）
    font_sizes = {
        "小二": 18, "二号": 22, "小三": 15, "三号": 16,
        "四号": 14, "小四": 12, "五号": 10.5
    }

    # 行距映射
    def get_line_spacing_value(spacing_text):
        if "1.5倍" in spacing_text:
            return 1.5
        elif "2倍" in spacing_text:
            return 2.0
        elif "20磅" in spacing_text:
            return 20
        elif "22磅" in spacing_text:
            return 22
        elif "28磅" in spacing_text:
            return 28
        return 1.5

    # 显示当前设置预览
    st.markdown(f"#### {icon('eye',16)} 当前格式预览", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 20px;">
        <div style="background: #f8fafc; border-radius: 10px; padding: 16px; border: 1px solid #e2e8f0;">
            <div style="font-size: 0.75rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">页边距</div>
            <div style="font-size: 0.9rem; color: #1e293b; line-height: 1.8;">
                上 {margin_top}cm · 下 {margin_bottom}cm<br>左 {margin_left}cm · 右 {margin_right}cm
            </div>
        </div>
        <div style="background: #f8fafc; border-radius: 10px; padding: 16px; border: 1px solid #e2e8f0;">
            <div style="font-size: 0.75rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">字体</div>
            <div style="font-size: 0.9rem; color: #1e293b; line-height: 1.8;">
                标题 {font_title}<br>正文 {font_body}<br>英文 {font_en}
            </div>
        </div>
        <div style="background: #f8fafc; border-radius: 10px; padding: 16px; border: 1px solid #e2e8f0;">
            <div style="font-size: 0.75rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">字号</div>
            <div style="font-size: 0.9rem; color: #1e293b; line-height: 1.8;">
                标题 {size_title}<br>章节 {size_chapter}<br>正文 {size_body}
            </div>
        </div>
        <div style="background: #f8fafc; border-radius: 10px; padding: 16px; border: 1px solid #e2e8f0;">
            <div style="font-size: 0.75rem; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px;">行距</div>
            <div style="font-size: 0.9rem; color: #1e293b; line-height: 1.8;">
                正文 {line_spacing}<br>{paragraph_spacing}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 填写信息
    st.markdown(f"### {icon('tag',16)} 第2步：填写论文信息", unsafe_allow_html=True)

    with st.expander("👤 基本信息", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            title = st.text_input("论文标题", "")
            author = st.text_input("作者姓名", "")
            student_id = st.text_input("学号", "")
        with col2:
            school = st.text_input("学校", "")
            major = st.text_input("专业", "")
            supervisor = st.text_input("指导教师", "")

    # 填写内容
    st.markdown(f"### {icon('tag',16)} 第3步：填写论文内容", unsafe_allow_html=True)

    st.markdown(f"#### {icon('edit',16)} 各章节内容", unsafe_allow_html=True)

    with st.expander("📄 摘要与关键词", expanded=True):
        abstract = st.text_area("摘要（中文）", height=120,
                               placeholder="本文设计并实现了一个基于物联网的智能环境监测系统...")
        abstract_en = st.text_area("Abstract（英文）", height=120,
                                  placeholder="This paper designs and implements an intelligent environment monitoring system based on IoT...")
        keywords = st.text_input("关键词（用逗号分隔）", "物联网, 环境监测, 传感器, ESP32, MQTT")

    with st.expander("📖 第一章 绪论", expanded=True):
        intro = st.text_area("引言内容", height=180,
                            placeholder="1.1 研究背景\n1.2 研究意义\n1.3 国内外研究现状\n1.4 论文结构安排")

    with st.expander("📖 第二章 相关技术与理论"):
        chapter2 = st.text_area("相关技术", height=180,
                               placeholder="2.1 物联网技术概述\n2.2 传感器技术\n2.3 无线通信协议\n2.4 云平台技术")

    with st.expander("📖 第三章 系统设计"):
        chapter3 = st.text_area("系统设计", height=180,
                               placeholder="3.1 系统需求分析\n3.2 系统架构设计\n3.3 硬件设计\n3.4 软件设计")

    with st.expander("📖 第四章 系统实现"):
        chapter4 = st.text_area("系统实现", height=180,
                               placeholder="4.1 硬件实现\n4.2 传感器数据采集\n4.3 数据传输实现\n4.4 上位机界面")

    with st.expander("📖 第五章 系统测试与结果分析"):
        chapter5 = st.text_area("测试与分析", height=180,
                               placeholder="5.1 测试环境\n5.2 功能测试\n5.3 性能测试\n5.4 结果分析")

    with st.expander("📖 第六章 总结与展望"):
        chapter6 = st.text_area("总结", height=150,
                               placeholder="6.1 工作总结\n6.2 不足与展望")

    # 生成Word文档
    st.markdown(f"### {icon('tag',16)} 第4步：生成Word文档", unsafe_allow_html=True)

    if st.button("生成Word文档", type="primary", use_container_width=True):
        try:
            from docx import Document
            from docx.shared import Pt, Cm, RGBColor
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            from docx.enum.style import WD_STYLE_TYPE
            from docx.oxml.ns import qn
            import io

            doc = Document()

            # 设置页面边距
            sections = doc.sections
            for section in sections:
                section.top_margin = Cm(margin_top)
                section.bottom_margin = Cm(margin_bottom)
                section.left_margin = Cm(margin_left)
                section.right_margin = Cm(margin_right)

            # 设置默认字体
            style = doc.styles['Normal']
            font = style.font
            font.name = font_body
            font.bold = bold_body
            font.size = Pt(font_sizes[size_body])
            style.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            # 计算行距
            line_spacing_value = get_line_spacing_value(line_spacing)
            pf = style.paragraph_format
            if "倍" in line_spacing:
                pf.line_spacing = line_spacing_value
            else:
                pf.line_spacing = Pt(line_spacing_value)

            # 标题
            title_para = doc.add_paragraph()
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            title_run = title_para.add_run(title)
            title_run.font.size = Pt(font_sizes[size_title])
            title_run.font.bold = bold_title
            title_run.font.name = font_title
            title_run.element.rPr.rFonts.set(qn('w:eastAsia'), font_title)

            # 作者信息
            info_para = doc.add_paragraph()
            info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            info_run = info_para.add_run(f"\n{author}\n{student_id}\n{school} {major}\n指导教师：{supervisor}")
            info_run.font.name = font_body
            info_run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            doc.add_page_break()

            # 摘要
            abstract_title = doc.add_heading('摘  要', level=1)
            for run in abstract_title.runs:
                run.font.name = font_title
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_title)

            abstract_para = doc.add_paragraph(abstract)
            for run in abstract_para.runs:
                run.font.name = font_body
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            keyword_para = doc.add_paragraph(f"\n关键词：{keywords}")
            for run in keyword_para.runs:
                run.font.name = font_body
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            doc.add_page_break()

            # Abstract
            abstract_en_title = doc.add_heading('Abstract', level=1)
            for run in abstract_en_title.runs:
                run.font.name = font_en

            abstract_en_para = doc.add_paragraph(abstract_en)
            for run in abstract_en_para.runs:
                run.font.name = font_en

            doc.add_page_break()

            # 目录占位
            toc_title = doc.add_heading('目  录', level=1)
            for run in toc_title.runs:
                run.font.name = font_title
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_title)

            toc_para = doc.add_paragraph('（请在Word中插入自动目录：引用 → 目录）')
            for run in toc_para.runs:
                run.font.name = font_body
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            doc.add_page_break()

            # 正文章节
            chapters = [
                ("第一章 绪论", intro),
                ("第二章 相关技术与理论", chapter2),
                ("第三章 系统设计", chapter3),
                ("第四章 系统实现", chapter4),
                ("第五章 系统测试与结果分析", chapter5),
                ("第六章 总结与展望", chapter6)
            ]

            for chapter_title, content in chapters:
                chapter_heading = doc.add_heading(chapter_title, level=1)
                for run in chapter_heading.runs:
                    run.font.name = font_title
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), font_title)
                    run.font.size = Pt(font_sizes[size_chapter])

                content_para = doc.add_paragraph(content)
                for run in content_para.runs:
                    run.font.name = font_body
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)
                    run.font.size = Pt(font_sizes[size_body])

                doc.add_page_break()

            # 参考文献
            ref_title = doc.add_heading('参考文献', level=1)
            for run in ref_title.runs:
                run.font.name = font_title
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_title)

            ref1 = doc.add_paragraph('[1] 作者. 文献标题[J]. 期刊名, 年份, 卷(期): 页码.')
            ref2 = doc.add_paragraph('[2] 作者. 文献标题[J]. 期刊名, 年份, 卷(期): 页码.')
            for run in ref1.runs:
                run.font.name = font_body
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)
            for run in ref2.runs:
                run.font.name = font_body
                run.element.rPr.rFonts.set(qn('w:eastAsia'), font_body)

            # 保存到BytesIO
            buffer = io.BytesIO()
            doc.save(buffer)
            buffer.seek(0)

            st.success("✅ Word文档已生成！")

            # 提供下载
            st.download_button(
                "下载Word文档",
                buffer.getvalue(),
                f"{title}.docx",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True
            )

            st.info("💡 **提示：** 下载后可在Word中：\n1. 插入自动目录（引用 → 目录）\n2. 插入页码（插入 → 页码）\n3. 检查格式是否符合要求")

        except ImportError:
            st.error("❌ 需要安装 python-docx 库：pip install python-docx")

# ==================== 论文写作 ====================
elif page == "writing":
    # 返回按钮
    if st.button("← 返回首页", key="back_writing"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('pen', 28)} IoT论文写作速查", unsafe_allow_html=True)
    st.markdown("### 写论文时随时查阅")

    # 两个核心功能
    tab1, tab2 = st.tabs(["论文结构", "IoT术语翻译"])

    with tab1:
        st.markdown(f"### {icon('book',20)} IoT毕业论文结构", unsafe_allow_html=True)

        # 精简的论文结构
        with st.expander("**第一章 绪论**", expanded=True):
            st.markdown("""
            **写什么：** 研究背景 → 研究意义 → 文献综述 → 论文结构

            **要点：** 背景从大到小，引用近3-5年文献
            """)

        with st.expander("**第二章 相关技术**"):
            st.markdown("""
            **写什么：** 物联网架构 → 传感器 → 通信协议 → 云平台

            **要点：** 每个技术说清楚：是什么→为什么选它
            """)

        with st.expander("**第三章 系统设计**"):
            st.markdown("""
            **写什么：** 需求分析 → 架构设计 → 硬件选型 → 软件设计

            **要点：** 画架构图、硬件选型表、软件流程图
            """)

        with st.expander("**第四章 系统实现**"):
            st.markdown("""
            **写什么：** 硬件实现 → 数据采集 → 数据传输 → 界面展示

            **要点：** 贴实物图、核心代码（带注释）、界面截图
            """)

        with st.expander("**第五章 测试与分析**"):
            st.markdown("""
            **写什么：** 测试环境 → 功能测试 → 性能测试 → 结果分析

            **要点：** 用图表展示结果，对比分析
            """)

        with st.expander("**第六章 总结与展望**"):
            st.markdown("""
            **写什么：** 工作总结 → 创新点 → 不足 → 未来展望

            **要点：** 总结具体，创新点明确，展望可行
            """)

    with tab2:
        st.markdown(f"### {icon('globe',20)} IoT专业术语翻译", unsafe_allow_html=True)

        # IoT专业词汇表
        iot_terms = {
            "传感器": "sensor",
            "执行器": "actuator",
            "网关": "gateway",
            "节点": "node",
            "拓扑": "topology",
            "协议": "protocol",
            "功耗": "power consumption",
            "带宽": "bandwidth",
            "延迟": "latency",
            "吞吐量": "throughput",
            "可靠性": "reliability",
            "安全性": "security",
            "可扩展性": "scalability",
            "实时性": "real-time performance",
            "低功耗广域网": "LPWAN",
            "边缘计算": "edge computing",
            "雾计算": "fog computing",
            "云平台": "cloud platform",
            "数据采集": "data acquisition",
            "远程监控": "remote monitoring",
            "智能灌溉": "intelligent irrigation",
            "环境监测": "environment monitoring",
            "智能家居": "smart home",
            "工业物联网": "IIoT",
        }

        # 表格展示
        import pandas as pd
        df_terms = pd.DataFrame([
            {"中文": cn, "英文": en} for cn, en in iot_terms.items()
        ])
        st.dataframe(df_terms, use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown(f"#### {icon('refresh',16)} 快速翻译", unsafe_allow_html=True)
        direction = st.radio("翻译方向", ["🇨🇳 中 → 🇬🇧 英", "🇬🇧 英 → 🇨🇳 中"], horizontal=True, key="translate_direction")
        input_text = st.text_area("输入文本", "本系统采用MQTT协议实现传感器数据的实时传输", height=80)

        if st.button("翻译", type="primary", use_container_width=True):
            result = input_text
            if direction == "🇨🇳 中 → 🇬🇧 英":
                for cn, en in iot_terms.items():
                    result = result.replace(cn, en)
            else:
                for cn, en in iot_terms.items():
                    result = result.replace(en, cn)
            st.info(f"**翻译结果：** {result}")

    with tab2:
        st.markdown(f"#### {icon('edit',16)} IoT论文常用句式（直接复制）", unsafe_allow_html=True)

        sentence_type = st.radio("句式类型", [
            "📌 开头句式",
            "📌 过渡句式",
            "📌 对比句式",
            "📌 总结句式"
        ], horizontal=True)

        sentences = {
            "📌 开头句式": [
                ("With the rapid development of IoT technology, ... has become a hot research topic.",
                 "物联网技术的快速发展，...已成为研究热点"),
                ("In recent years, the demand for ... in the field of IoT has been growing rapidly.",
                 "近年来，物联网领域对...的需求快速增长"),
                ("Traditional ... systems suffer from limitations such as ...",
                 "传统...系统存在...等局限性"),
            ],
            "📌 过渡句式": [
                ("To address the above challenges, this paper proposes ...",
                 "为了解决上述挑战，本文提出..."),
                ("Based on the analysis of existing methods, we design ...",
                 "基于对现有方法的分析，我们设计了..."),
                ("The key innovation of our approach lies in ...",
                 "我们方法的关键创新在于..."),
            ],
            "📌 对比句式": [
                ("Compared with existing methods, our approach achieves ...",
                 "与现有方法相比，我们的方法实现了..."),
                ("Table 1 shows the comparison between different protocols.",
                 "表1展示了不同协议之间的对比"),
                ("The experimental results demonstrate that ...",
                 "实验结果表明..."),
            ],
            "📌 总结句式": [
                ("In this paper, we have proposed ... and implemented ...",
                 "本文提出并实现了..."),
                ("The main contributions of this paper are summarized as follows:",
                 "本文的主要贡献总结如下："),
                ("The experimental results verify the effectiveness of the proposed method.",
                 "实验结果验证了所提方法的有效性"),
            ]
        }

        for en, cn in sentences[sentence_type]:
            with st.expander(f"💡 {en[:50]}..."):
                st.markdown(f"**英文：** {en}")
                st.markdown(f"**中文：** {cn}")
                st.code(en, language=None)

# ==================== 文件管理 ====================
elif page == "file":
    # 返回按钮
    if st.button("← 返回首页", key="back_file"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown(f"# {icon('folder', 28)} 文件管理", unsafe_allow_html=True)
    st.markdown("### 管理你的搜索结果")

    # 统计卡片
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        papers_count = len([f for f in os.listdir("data/papers") if f.endswith(".csv")]) if os.path.exists("data/papers") else 0
        st.markdown(f"""
        <div style="background: rgba(255, 255, 255, 0.85);
                    padding: 20px; border-radius: 12px; border: 1px solid #e2e8f0; color: #374151; text-align: center; backdrop-filter: blur(10px);">
            <div style="font-size: 2.5rem;">{icon('file-text',40)}</div>
            <div style="font-size: 2rem; font-weight: 600; color: #4a7ab5;">{papers_count}</div>
            <div style="color: #6b7280;">搜索记录</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        total_size = 0
        if os.path.exists("data/papers"):
            for f in os.listdir("data/papers"):
                total_size += os.path.getsize(f"data/papers/{f}")
            for f in os.listdir("data/charts"):
                total_size += os.path.getsize(f"data/charts/{f}")
        size_mb = round(total_size / 1024 / 1024, 2)
        st.markdown(f"""
        <div style="background: rgba(255, 255, 255, 0.85);
                    padding: 20px; border-radius: 12px; border: 1px solid #e2e8f0; color: #374151; text-align: center; backdrop-filter: blur(10px);">
            <div style="font-size: 2.5rem;">{icon('save',40)}</div>
            <div style="font-size: 2rem; font-weight: 600; color: #4a7ab5;">{size_mb} MB</div>
            <div style="color: #6b7280;">占用空间</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    tab1, tab2 = st.tabs(["搜索结果", "清除记录"])

    with tab1:
        st.markdown(f"### {icon('file-text',20)} 搜索结果", unsafe_allow_html=True)

        if os.path.exists("data/papers"):
            files = [f for f in os.listdir("data/papers") if f.endswith(".csv")]

            if files:
                # 文件列表
                for file in files:
                    df = pd.read_csv(f"data/papers/{file}")
                    file_size = os.path.getsize(f"data/papers/{file}")
                    file_size_kb = round(file_size / 1024, 1)

                    with st.expander(f"📄 {file} — {len(df)}篇论文 · {file_size_kb}KB", expanded=False):
                        st.dataframe(df, use_container_width=True)

                        col1, col2, col3 = st.columns([1, 2, 1])
                        with col1:
                            csv = df.to_csv(index=False, encoding="utf-8")
                            st.download_button("📥 下载CSV", csv, file, "text/csv",
                                             key=f"download_{file}", use_container_width=True)
                        with col2:
                            create_time = pd.to_datetime(os.path.getctime(f"data/papers/{file}"), unit='s').strftime('%Y-%m-%d %H:%M')
                            st.caption(f"📅 创建于 {create_time}")
                        with col3:
                            if st.button("🗑️ 删除", key=f"delete_{file}", use_container_width=True):
                                os.remove(f"data/papers/{file}")
                                st.success("✅ 已删除")
                                st.rerun()
                    
            else:
                st.markdown("""
                <div style="text-align: center; padding: 40px; background: #f8fafc; border-radius: 12px; border: 1px solid #e2e8f0;">
                    <div style="font-size: 4rem;">📭</div>
                    <div style="font-size: 1.2rem; color: #64748b; margin: 20px 0;">还没有搜索记录</div>
                    <div style="color: #94a3b8;">
                        <p>如何保存搜索结果？</p>
                        <p>1. 去「论文检索」搜索论文</p>
                        <p>2. 点击「保存搜索结果」</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📭 数据目录不存在")

    with tab2:
        st.markdown(f"### {icon('trash',20)} 清除记录", unsafe_allow_html=True)

        st.warning("⚠️ **注意：** 清除后无法恢复，请谨慎操作！")

        st.markdown("#### 📄 清除搜索记录")

        papers_files = [f for f in os.listdir("data/papers") if f.endswith(".csv")] if os.path.exists("data/papers") else []

        if papers_files:
            st.info(f"当前有 **{len(papers_files)}** 个搜索记录")

            clear_all_papers = st.checkbox("清除所有搜索记录", key="clear_papers")
            if clear_all_papers:
                selected_papers = st.multiselect("或选择要删除的文件", papers_files, key="select_papers")
            else:
                selected_papers = []

            if st.button("清除搜索记录", type="primary", use_container_width=True,
                       disabled=not (clear_all_papers or selected_papers),
                       key="btn_clear_papers"):
                files_to_delete = papers_files if clear_all_papers else selected_papers
                for f in files_to_delete:
                    os.remove(f"data/papers/{f}")
                st.success(f"✅ 已删除 {len(files_to_delete)} 个文件")
        else:
            st.info("📭 没有搜索记录")
