# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import tkinter as tk
from tkinter import ttk
import threading
import time

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG_COLOR = RGBColor(10, 14, 39)
ACCENT1 = RGBColor(0, 212, 255)
ACCENT2 = RGBColor(123, 47, 247)
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(180, 180, 200)

root = tk.Tk()
root.title("PPT Generation Progress")
root.geometry("400x500")
root.configure(bg='#0a0e27')

status_label = tk.Label(root, text="Starting...", font=("Arial", 14), fg='#00d4ff', bg='#0a0e27')
status_label.pack(pady=20)

progress = ttk.Progressbar(root, length=300, mode='determinate')
progress.pack(pady=10)

slide_list = tk.Listbox(root, width=50, height=20, bg='#1a1f4e', fg='white', font=("Arial", 10))
slide_list.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

def update_status(text, slide_num=None):
    status_label.config(text=text)
    if slide_num:
        progress['value'] = slide_num / 14 * 100
        slide_list.insert(tk.END, f"  Slide {slide_num}: {text}")
        slide_list.see(tk.END)
    root.update()

def set_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR

def add_text(slide, left, top, width, height, text, size=18, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = align
    return tf

def add_rect(slide, left, top, width, height, fill_color=None, border_color=ACCENT1):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color or RGBColor(15, 20, 50)
    shape.line.color.rgb = border_color
    shape.line.width = Pt(2)
    return shape

def add_circle(slide, left, top, size, text, fill=ACCENT1):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(top), Inches(size), Inches(size))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(16)
    p.font.color.rgb = BG_COLOR
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

def generate_ppt():
    time.sleep(0.5)

    # Slide 1: Cover
    update_status("Creating cover slide...", 1)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 1, 1.5, 11, 1.2, "王者荣耀智能BP系统", size=52, color=ACCENT1, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 1, 3, 11, 0.8, "系统设计汇报", size=28, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(slide, 1, 4.5, 11, 0.6, "多Agent架构  |  智能策略推荐  |  实时数据分析", size=20, color=GRAY, align=PP_ALIGN.CENTER)
    add_text(slide, 1, 6, 11, 0.5, "2026年5月28日", size=16, color=GRAY, align=PP_ALIGN.CENTER)
    time.sleep(0.3)

    # Slide 2: Contents
    update_status("Creating contents slide...", 2)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "汇报大纲", size=36, color=ACCENT1, bold=True)
    items = ["项目概述 - 目标、核心功能、技术栈", "系统架构 - 4 Agent协作架构", "Agent详细设计 - 各Agent职责与实现", "数据流与流程 - 首次运行、BP分析流程", "UI设计规范 - 现代科技感界面", "项目结构与扩展 - 目录规划、后续发展"]
    for i, item in enumerate(items):
        add_rect(slide, 0.8, 1.3 + i*0.9, 11.5, 0.7)
        add_text(slide, 1, 1.4 + i*0.9, 0.5, 0.5, f"0{i+1}", size=24, color=ACCENT1, bold=True)
        add_text(slide, 1.8, 1.45 + i*0.9, 10, 0.5, item, size=20, color=WHITE)
    time.sleep(0.3)

    # Slide 3: Overview
    update_status("Creating overview slide...", 3)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "项目概述", size=36, color=ACCENT1, bold=True)
    cards = [("项目目标", "构建智能BP辅助系统\n通过多Agent架构自动化数据分析\n用户只需输入简单信息即可获得专业BP建议", 0.8), ("核心功能", "自动采集英雄数据\n分析版本强度与克制关系\n智能推荐最佳选择\nWeb界面可视化展示", 4.6), ("技术栈", "后端: Python + FastAPI\n爬虫: Requests + BeautifulSoup\n分析: Pandas + NumPy\n前端: Vue 3 + Element Plus", 8.4)]
    for title, content, left in cards:
        add_rect(slide, left, 1.2, 3.5, 5.5)
        add_text(slide, left+0.2, 1.4, 3, 0.5, title, size=22, color=ACCENT1, bold=True)
        add_text(slide, left+0.2, 2.2, 3, 4, content, size=16, color=GRAY)
    time.sleep(0.3)

    # Slide 4: Architecture
    update_status("Creating architecture slide...", 4)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "系统架构", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 4.5, 1.0, 4.3, 0.8)
    add_text(slide, 4.7, 1.1, 4, 0.6, "用户输入界面（楼层、队友、对方英雄）", size=14, color=WHITE, align=PP_ALIGN.CENTER)
    add_rect(slide, 4.5, 2.4, 4.3, 0.8, border_color=ACCENT2)
    add_text(slide, 4.7, 2.5, 4, 0.6, "Agent 调度中心（Orchestrator）", size=14, color=WHITE, align=PP_ALIGN.CENTER)
    agents = [("Agent 1", "数据采集", 0.8), ("Agent 2", "数据分析", 3.8), ("Agent 3", "BP策略", 6.8), ("Agent 4", "结果呈现", 9.8)]
    for name, desc, left in agents:
        add_rect(slide, left, 3.8, 2.8, 1.0, border_color=ACCENT2)
        add_text(slide, left+0.2, 3.9, 2.4, 0.4, name, size=18, color=ACCENT2, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, left+0.2, 4.35, 2.4, 0.4, desc, size=14, color=GRAY, align=PP_ALIGN.CENTER)
    outputs = [("爬虫数据", 0.8), ("分析结果", 3.8), ("BP建议", 6.8), ("Web页面", 9.8)]
    for text, left in outputs:
        add_rect(slide, left, 5.4, 2.8, 0.7, RGBColor(10, 14, 39), ACCENT1)
        add_text(slide, left+0.2, 5.5, 2.4, 0.5, text, size=14, color=ACCENT1, align=PP_ALIGN.CENTER)
    time.sleep(0.3)

    # Slide 5: Agent Table
    update_status("Creating agent table slide...", 5)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "Agent职责划分", size=36, color=ACCENT1, bold=True)
    headers = ["Agent", "职责", "输入", "输出"]
    rows = [
        ["Agent 1\n数据采集", "爬取英雄数据", "无", "heroes.json\nmeta_data.json\ncounters.json"],
        ["Agent 2\n数据分析", "分析版本强度\n和克制关系", "JSON数据文件", "hero_scores.json\ncounter_graph.json\nsynergy_rules.json"],
        ["Agent 3\nBP策略", "生成推荐建议", "用户输入\n+ 分析结果", "recommendations.json"],
        ["Agent 4\n结果呈现", "Web界面展示", "recommendations.json", "可视化页面"],
    ]
    col_widths = [2.5, 3, 3, 4.3]
    x_start = 0.8
    for j, h in enumerate(headers):
        add_rect(slide, x_start, 1.2, col_widths[j]-0.1, 0.6, RGBColor(0, 50, 80))
        add_text(slide, x_start+0.1, 1.3, col_widths[j]-0.3, 0.4, h, size=16, color=ACCENT1, bold=True, align=PP_ALIGN.CENTER)
        x_start += col_widths[j]
    for i, row in enumerate(rows):
        x_start = 0.8
        for j, cell in enumerate(row):
            add_rect(slide, x_start, 1.9+i*1.3, col_widths[j]-0.1, 1.2)
            color = ACCENT2 if j == 0 else GRAY
            add_text(slide, x_start+0.15, 2.0+i*1.3, col_widths[j]-0.4, 1.0, cell, size=13, color=color, bold=(j==0))
            x_start += col_widths[j]
    time.sleep(0.3)

    # Slide 6: Agent 1
    update_status("Creating Agent 1 slide...", 6)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "Agent 1: 数据采集", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.2, 5.8, 5.5)
    add_text(slide, 1.0, 1.4, 5.4, 0.5, "数据源", size=22, color=ACCENT1, bold=True)
    add_text(slide, 1.0, 2.0, 5.4, 1, "• 王者荣耀官网英雄页面\n• 第三方数据网站（NGA、百度百科等）", size=16, color=GRAY)
    add_text(slide, 1.0, 3.2, 5.4, 0.5, "采集内容", size=22, color=ACCENT1, bold=True)
    add_text(slide, 1.0, 3.8, 5.4, 2.5, "• 英雄基础信息（ID、名称、定位、技能）\n• 版本数据（胜率、登场率、禁用率）\n• 克制关系（英雄A vs B胜率）", size=16, color=GRAY)
    add_rect(slide, 7, 1.2, 5.8, 5.5)
    add_text(slide, 7.2, 1.4, 5.4, 0.5, "输出文件", size=22, color=ACCENT2, bold=True)
    files = [("heroes.json", "英雄基础数据"), ("meta_data.json", "版本统计数据"), ("counters.json", "克制关系数据")]
    for i, (fname, desc) in enumerate(files):
        add_rect(slide, 7.3, 2.2+i*1.5, 5.2, 1.2)
        add_text(slide, 7.5, 2.4+i*1.5, 4.8, 0.4, fname, size=18, color=ACCENT1, bold=True)
        add_text(slide, 7.5, 2.9+i*1.5, 4.8, 0.4, desc, size=14, color=GRAY)
    time.sleep(0.3)

    # Slide 7: Agent 2
    update_status("Creating Agent 2 slide...", 7)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "Agent 2: 数据分析", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.2, 5.8, 5.5)
    add_text(slide, 1.0, 1.4, 5.4, 0.5, "版本强度评分（T度）", size=22, color=ACCENT1, bold=True)
    add_rect(slide, 1.0, 2.1, 5.4, 0.8, RGBColor(0, 50, 80))
    add_text(slide, 1.2, 2.2, 5, 0.6, "综合评分 = 胜率x0.5 + 登场率x0.3 + 禁用率x0.2", size=14, color=ACCENT1)
    tiers = [("T0", "前10%", RGBColor(255,107,107)), ("T1", "10%-30%", RGBColor(255,167,38)), ("T2", "30%-60%", RGBColor(102,187,106)), ("T3", "60%后", RGBColor(120,144,156))]
    for i, (t, pct, c) in enumerate(tiers):
        add_rect(slide, 1.0+i*1.35, 3.2, 1.2, 0.6, c)
        add_text(slide, 1.0+i*1.35, 3.25, 1.2, 0.5, f"{t}\n{pct}", size=11, color=BG_COLOR, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 1.0, 4.2, 5.4, 0.5, "克制关系图谱", size=22, color=ACCENT1, bold=True)
    add_text(slide, 1.0, 4.8, 5.4, 1.5, "• 强克制：胜率差 > 8%\n• 弱克制：胜率差 5%-8%\n• 均势：胜率差 < 5%", size=16, color=GRAY)
    add_rect(slide, 7, 1.2, 5.8, 5.5)
    add_text(slide, 7.2, 1.4, 5.4, 0.5, "阵容协同性", size=22, color=ACCENT2, bold=True)
    add_text(slide, 7.2, 2.0, 5.4, 3, "• 前中后期节奏搭配\n• 物理/法术伤害平衡\n• 控制/输出/坦度配比\n• 开团/保护能力", size=16, color=GRAY)
    add_text(slide, 7.2, 4.5, 5.4, 0.5, "输出文件", size=22, color=ACCENT2, bold=True)
    add_text(slide, 7.2, 5.1, 5.4, 1.5, "• hero_scores.json - 英雄评分\n• counter_graph.json - 克制图谱\n• synergy_rules.json - 协同规则", size=16, color=GRAY)
    time.sleep(0.3)

    # Slide 8: Agent 3
    update_status("Creating Agent 3 slide...", 8)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "Agent 3: BP策略", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.2, 5.8, 5.5)
    add_text(slide, 1.0, 1.4, 5.4, 0.5, "输入参数", size=22, color=ACCENT1, bold=True)
    add_rect(slide, 1.0, 2.0, 5.4, 2.5, RGBColor(0, 50, 80))
    add_text(slide, 1.2, 2.1, 5, 2.3, '{\n  "floor": 3,\n  "team_picks": ["鲁班七号", "小乔"],\n  "enemy_picks": ["李白", "貂蝉"],\n  "banned": ["大乔", "盾山"]\n}', size=14, color=ACCENT1)
    add_rect(slide, 7, 1.2, 5.8, 5.5)
    add_text(slide, 7.2, 1.4, 5.4, 0.5, "决策逻辑", size=22, color=ACCENT2, bold=True)
    steps = [("1", "筛选英雄池", "排除已选、已禁用英雄"), ("2", "多维度评分", "版本强度x0.3 + 克制x0.4 + 协同x0.3"), ("3", "排序输出", "TOP 5推荐英雄 + 推荐理由")]
    for i, (num, title, desc) in enumerate(steps):
        y = 2.2 + i*1.5
        add_circle(slide, 7.4, y, 0.6, num, ACCENT2)
        add_text(slide, 8.2, y, 4.4, 0.4, title, size=18, color=WHITE, bold=True)
        add_text(slide, 8.2, y+0.5, 4.4, 0.4, desc, size=14, color=GRAY)
    time.sleep(0.3)

    # Slide 9: Agent 4
    update_status("Creating Agent 4 slide...", 9)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "Agent 4: 结果呈现", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.0, 12, 6.2)
    add_rect(slide, 1.0, 1.2, 5.5, 5.8, RGBColor(15, 20, 50), ACCENT2)
    add_text(slide, 1.2, 1.4, 5, 0.5, "输入区域", size=20, color=ACCENT2, bold=True)
    add_text(slide, 1.2, 2.0, 5, 4, "楼层选择下拉框\n\n队友已选英雄标签\n[鲁班七号] [小乔]\n\n对方已选英雄标签\n[李白] [貂蝉]\n\n已禁用英雄标签\n[大乔] [盾山]", size=14, color=GRAY)
    add_rect(slide, 1.5, 5.5, 4.5, 0.7, ACCENT1)
    add_text(slide, 1.5, 5.6, 4.5, 0.5, "开始分析", size=18, color=BG_COLOR, bold=True, align=PP_ALIGN.CENTER)
    add_rect(slide, 6.8, 1.2, 5.8, 5.8, RGBColor(15, 20, 50), ACCENT1)
    add_text(slide, 7.0, 1.4, 5.4, 0.5, "推荐结果", size=20, color=ACCENT1, bold=True)
    add_rect(slide, 7.0, 2.1, 5.4, 1.5, RGBColor(0, 50, 80))
    add_text(slide, 7.2, 2.2, 5, 0.4, "TOP1: 吕布", size=18, color=ACCENT1, bold=True)
    add_text(slide, 7.2, 2.7, 5, 0.8, "评分: 92 | T1\n版本T1强度、克制李白、配合小乔", size=14, color=GRAY)
    add_rect(slide, 7.0, 3.8, 5.4, 1.5, RGBColor(50, 20, 80))
    add_text(slide, 7.2, 3.9, 5, 0.4, "TOP2: 花木兰", size=18, color=ACCENT2, bold=True)
    add_text(slide, 7.2, 4.4, 5, 0.8, "评分: 88 | T1\n版本T1强度、克制貂蝉、提供前排坦度", size=14, color=GRAY)
    time.sleep(0.3)

    # Slide 10: Data Flow
    update_status("Creating data flow slide...", 10)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "系统运行流程", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.2, 5.8, 5.5)
    add_text(slide, 1.0, 1.4, 5.4, 0.5, "首次运行流程", size=22, color=ACCENT1, bold=True)
    steps1 = ["启动后端服务", "用户访问Web界面", "点击'初始化数据'", "Agent 1 采集数据", "Agent 2 分析生成评分", "系统就绪"]
    for i, s in enumerate(steps1):
        y = 2.1 + i*0.75
        add_circle(slide, 1.2, y, 0.5, str(i+1))
        add_text(slide, 2.0, y+0.05, 4, 0.5, s, size=16, color=GRAY)
    add_rect(slide, 7, 1.2, 5.8, 5.5)
    add_text(slide, 7.2, 1.4, 5.4, 0.5, "BP分析流程", size=22, color=ACCENT2, bold=True)
    steps2 = ["用户输入信息", "点击'开始分析'", "Agent 3 读取分析结果", "计算推荐", "返回TOP 5英雄", "Agent 4 渲染结果"]
    for i, s in enumerate(steps2):
        y = 2.1 + i*0.75
        add_circle(slide, 7.4, y, 0.5, str(i+1), ACCENT2)
        add_text(slide, 8.2, y+0.05, 4, 0.5, s, size=16, color=GRAY)
    time.sleep(0.3)

    # Slide 11: UI Design
    update_status("Creating UI design slide...", 11)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "UI设计规范", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.2, 5.8, 5.5)
    add_text(slide, 1.0, 1.4, 5.4, 0.5, "色彩方案", size=22, color=ACCENT1, bold=True)
    colors = [("主色调", RGBColor(10,14,39)), ("霓虹蓝", ACCENT1), ("霓虹紫", ACCENT2)]
    for i, (name, c) in enumerate(colors):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0+i*1.8), Inches(2.2), Inches(1.6), Inches(1.0))
        shape.fill.solid()
        shape.fill.fore_color.rgb = c
        shape.line.color.rgb = c
        add_text(slide, 1.0+i*1.8, 3.3, 1.6, 0.4, name, size=12, color=GRAY, align=PP_ALIGN.CENTER)
    add_text(slide, 1.0, 4.0, 5.4, 2.5, "• 深蓝渐变背景\n• 白色 + 半透明文字\n• 深色磨砂玻璃效果", size=16, color=GRAY)
    add_rect(slide, 7, 1.2, 5.8, 5.5)
    add_text(slide, 7.2, 1.4, 5.4, 0.5, "视觉元素", size=22, color=ACCENT2, bold=True)
    add_text(slide, 7.2, 2.0, 5.4, 5, "• 毛玻璃效果 (backdrop-filter: blur)\n• 霓虹光晕边框 (box-shadow + glow)\n• 渐变按钮和卡片\n• 微动画（hover发光、加载脉冲）\n• 科技感图标和分隔线\n\n组件风格:\n• 卡片：圆角、半透明、发光边框\n• 按钮：渐变背景、hover发光\n• 进度条：渐变填充、粒子动画", size=16, color=GRAY)
    time.sleep(0.3)

    # Slide 12: Structure
    update_status("Creating structure slide...", 12)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "项目结构", size=36, color=ACCENT1, bold=True)
    add_rect(slide, 0.8, 1.0, 12, 6.2)
    structure = """Honor of King/
├── backend/
│   ├── main.py              # FastAPI入口
│   ├── orchestrator.py      # Agent调度中心
│   ├── agents/
│   │   ├── data_collector.py    # Agent 1: 数据采集
│   │   ├── data_analyzer.py     # Agent 2: 数据分析
│   │   ├── bp_strategist.py     # Agent 3: BP策略
│   │   └── result_presenter.py  # Agent 4: 结果呈现
│   ├── data/                  # JSON数据文件
│   └── utils/                 # 爬虫、分析工具
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── components/        # InputPanel, ResultPanel, StatusPanel
│   │   └── api/
│   └── package.json
├── docs/
└── README.md"""
    add_text(slide, 1.0, 1.2, 11.5, 5.8, structure, size=14, color=GRAY)
    time.sleep(0.3)

    # Slide 13: Future
    update_status("Creating future slide...", 13)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 0.5, 0.3, 5, 0.6, "后续扩展", size=36, color=ACCENT1, bold=True)
    cards = [("功能扩展", "• 支持更多游戏模式\n• 历史BP记录保存\n• 多账号数据对比", 0.8), ("数据扩展", "• 实时版本更新推送\n• 职业比赛数据分析\n• 高端局数据参考", 4.6), ("算法扩展", "• 机器学习模型预测\n• 对手习惯分析\n• 动态权重调整", 8.4)]
    for title, content, left in cards:
        add_rect(slide, left, 1.2, 3.5, 5.5)
        add_text(slide, left+0.2, 1.4, 3, 0.5, title, size=22, color=ACCENT1, bold=True)
        add_text(slide, left+0.2, 2.2, 3, 4, content, size=16, color=GRAY)
    time.sleep(0.3)

    # Slide 14: Thanks
    update_status("Creating thanks slide...", 14)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_text(slide, 1, 2, 11, 1.5, "谢谢", size=72, color=ACCENT1, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, 1, 3.8, 11, 0.8, "王者荣耀智能BP系统设计汇报", size=28, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(slide, 1, 5, 11, 0.6, "多Agent架构  |  智能策略推荐  |  实时数据分析", size=20, color=GRAY, align=PP_ALIGN.CENTER)

    output = r"C:\Users\20907\Desktop\Honor of King\ppt\王者荣耀智能BP系统设计.pptx"
    prs.save(output)
    update_status(f"Done! Saved to: {output}")
    time.sleep(2)
    root.quit()

thread = threading.Thread(target=generate_ppt)
thread.daemon = True
thread.start()

root.mainloop()
