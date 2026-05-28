# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

王者荣耀智能BP系统 - 基于多Agent架构的英雄选择推荐系统。后端使用Python + FastAPI，前端使用Vue 3 + Vite。

## 常用命令

### 后端开发
```bash
# 安装依赖
pip install -r requirements.txt

# 启动后端服务（默认端口8000）
python backend/main.py

# 运行单个Agent测试
python backend/agents/data_collector.py
python backend/agents/data_analyzer.py
python backend/agents/bp_strategist.py
python backend/orchestrator.py
```

### 前端开发
```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器（默认端口5173）
npm run dev

# 构建生产版本
npm run build
```

## 架构要点

### 多Agent数据流
系统采用4个Agent串联处理：数据采集 → 数据分析 → BP策略 → 结果呈现。`Orchestrator`类（`backend/orchestrator.py`）负责调度所有Agent，管理执行状态。

### 后端模块划分
- `backend/agents/` - 三个业务Agent各自独立，通过JSON文件传递数据
- `backend/utils/` - 爬虫工具（crawler.py）和分析工具（analyzer.py）被Agent调用
- `backend/data/` - 所有中间数据和最终结果存储为JSON文件

### 前端组件结构
- `App.vue` - 主容器，管理全局状态和API调用
- `InputPanel.vue` - 用户输入（楼层、英雄选择）
- `ResultPanel.vue` - 推荐结果展示
- `StatusPanel.vue` - Agent执行状态显示

### API接口
后端提供4个REST接口：`/api/initialize`（初始化数据）、`/api/analyze`（BP分析）、`/api/heroes`（英雄列表）、`/api/status`（状态查询）。前端通过`frontend/src/api/index.js`封装调用。

## 关键配置

- 后端CORS已配置为允许所有来源（开发模式）
- 英雄数据通过爬取王者荣耀官网获取，存储在`backend/data/heroes.json`
- BP评分算法：版本强度×0.3 + 克制关系×0.4 + 阵容协同×0.3
