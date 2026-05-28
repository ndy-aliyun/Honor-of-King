# 王者荣耀智能BP系统实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个智能BP辅助系统，通过多Agent架构自动分析英雄数据并推荐最佳选择

**Architecture:** Python后端(FastAPI) + Vue前端(Element Plus)，4个Agent串联执行，数据存储使用JSON文件

**Tech Stack:** Python 3.10+, FastAPI, Requests, BeautifulSoup, Pandas, NumPy, Vue 3, Element Plus, Vite

---

## 项目初始化

### Task 1: 创建项目结构

**Files:**
- Create: `backend/` 目录结构
- Create: `frontend/` 目录结构
- Create: `requirements.txt`
- Create: `package.json`

- [ ] 创建后端目录结构
- [ ] 创建前端项目 (Vite + Vue 3)
- [ ] 配置Python依赖
- [ ] 初始化Git仓库

---

## Agent 1: 数据采集

### Task 2: 实现爬虫工具

**Files:**
- Create: `backend/utils/crawler.py`
- Create: `backend/data/heroes.json`

- [ ] 实现网页请求封装（含重试机制）
- [ ] 实现英雄列表页爬取
- [ ] 实现英雄详情页爬取
- [ ] 测试爬取10个英雄数据

### Task 3: 实现数据采集Agent

**Files:**
- Create: `backend/agents/data_collector.py`
- Create: `backend/data/meta_data.json`
- Create: `backend/data/counters.json`

- [ ] 实现英雄基础信息采集
- [ ] 实现版本数据采集（胜率、登场率等）
- [ ] 实现克制关系数据采集
- [ ] 数据存储到JSON文件

---

## Agent 2: 数据分析

### Task 4: 实现分析工具

**Files:**
- Create: `backend/utils/analyzer.py`

- [ ] 实现版本强度评分算法（T度划分）
- [ ] 实现克制关系图谱构建
- [ ] 实现阵容协同性规则生成

### Task 5: 实现数据分析Agent

**Files:**
- Create: `backend/agents/data_analyzer.py`
- Create: `backend/data/hero_scores.json`
- Create: `backend/data/counter_graph.json`
- Create: `backend/data/synergy_rules.json`

- [ ] 调用分析工具处理采集数据
- [ ] 生成英雄评分文件
- [ ] 生成克制关系图文件
- [ ] 生成阵容协同规则文件

---

## Agent 3: BP策略

### Task 6: 实现BP策略Agent

**Files:**
- Create: `backend/agents/bp_strategist.py`

- [ ] 实现可选英雄池筛选（排除已选、已禁用）
- [ ] 实现多维度评分计算（版本强度×0.3 + 克制分×0.4 + 协同分×0.3）
- [ ] 实现TOP 5推荐生成
- [ ] 实现推荐理由生成

---

## Agent 4: 调度中心

### Task 7: 实现Agent调度器

**Files:**
- Create: `backend/orchestrator.py`

- [ ] 实现一键触发流程（串联Agent 1→2→3）
- [ ] 实现Agent执行状态跟踪
- [ ] 实现错误处理和日志记录

---

## 后端API

### Task 8: 实现FastAPI接口

**Files:**
- Create: `backend/main.py`

- [ ] 实现初始化接口（触发数据采集和分析）
- [ ] 实现BP分析接口（接收用户输入，返回推荐）
- [ ] 实现状态查询接口
- [ ] 配置CORS跨域

---

## 前端界面

### Task 9: 实现输入面板组件

**Files:**
- Create: `frontend/src/components/InputPanel.vue`

- [ ] 实现楼层选择下拉框（1-10）
- [ ] 实现英雄选择器（支持搜索）
- [ ] 实现队友已选、对方已选、已禁用输入
- [ ] 实现开始分析按钮

### Task 10: 实现结果展示组件

**Files:**
- Create: `frontend/src/components/ResultPanel.vue`

- [ ] 实现TOP 5推荐卡片展示
- [ ] 显示英雄名称、评分、T度
- [ ] 显示推荐理由列表

### Task 11: 实现状态面板组件

**Files:**
- Create: `frontend/src/components/StatusPanel.vue`

- [ ] 实现Agent执行进度条
- [ ] 实现状态文字显示（数据采集→分析→策略生成）

### Task 12: 实现科技感UI主题

**Files:**
- Modify: `frontend/src/App.vue`
- Create: `frontend/src/styles/theme.css`

- [ ] 实现深蓝渐变背景
- [ ] 实现毛玻璃效果卡片
- [ ] 实现霓虹发光边框和按钮
- [ ] 实现微动画（hover发光、加载脉冲）

### Task 13: 集成前后端

**Files:**
- Modify: `frontend/src/api/index.js`
- Modify: `frontend/src/App.vue`

- [ ] 实现API调用封装
- [ ] 联调初始化流程
- [ ] 联调BP分析流程

---

## 测试与部署

### Task 14: 端到端测试

- [ ] 测试完整BP流程（输入→分析→推荐）
- [ ] 测试错误场景（网络异常、数据缺失）
- [ ] 优化用户体验

### Task 15: 编写文档

- [ ] 编写README使用说明
- [ ] 编写API接口文档

---

## 执行顺序

```
Task 1 → Task 2 → Task 3 → Task 4 → Task 5 → Task 6 → Task 7 → Task 8 → Task 9 → Task 10 → Task 11 → Task 12 → Task 13 → Task 14 → Task 15
```

预计工作量：15-20小时
