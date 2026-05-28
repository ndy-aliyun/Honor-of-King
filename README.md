# 王者荣耀智能BP系统

基于多Agent架构的智能BP（Ban/Pick）辅助系统，通过自动化数据分析和策略推荐，帮助玩家做出最佳英雄选择。

## 功能特性

- **智能数据采集**：自动爬取王者荣耀英雄数据
- **深度数据分析**：版本强度评分、克制关系图谱、阵容协同规则
- **智能BP推荐**：根据楼层、已选英雄等信息，推荐TOP5最佳选择
- **科技感界面**：现代化UI设计，深蓝渐变、毛玻璃效果、霓虹发光

## 技术栈

### 后端
- Python 3.10+
- FastAPI
- Requests + BeautifulSoup (爬虫)
- Pandas + NumPy (数据分析)

### 前端
- Vue 3
- Element Plus
- Vite

## 项目结构

```
Honor of King/
├── backend/
│   ├── main.py              # FastAPI入口
│   ├── orchestrator.py      # Agent调度中心
│   ├── agents/
│   │   ├── data_collector.py    # 数据采集Agent
│   │   ├── data_analyzer.py     # 数据分析Agent
│   │   └── bp_strategist.py     # BP策略Agent
│   ├── data/                # 数据文件
│   └── utils/
│       ├── crawler.py       # 爬虫工具
│       └── analyzer.py      # 分析工具
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── components/
│   │   │   ├── InputPanel.vue
│   │   │   ├── ResultPanel.vue
│   │   │   └── StatusPanel.vue
│   │   ├── api/
│   │   └── styles/
│   └── package.json
└── docs/
```

## 快速开始

### 1. 安装后端依赖

```bash
cd "Honor of King"
pip install -r requirements.txt
```

### 2. 安装前端依赖

```bash
cd frontend
npm install
```

### 3. 启动后端服务

```bash
cd "Honor of King"
python backend/main.py
```

后端服务将在 http://localhost:8000 启动

### 4. 启动前端服务

```bash
cd frontend
npm run dev
```

前端服务将在 http://localhost:5173 启动

## API接口

### 初始化数据
```
POST /api/initialize
```
触发数据采集和分析流程

### BP分析
```
POST /api/analyze
Content-Type: application/json

{
  "floor": 3,
  "team_picks": ["小乔", "鲁班七号"],
  "enemy_picks": ["李白", "貂蝉"],
  "banned": ["大乔", "盾山"]
}
```

### 获取英雄列表
```
GET /api/heroes
```

### 获取状态
```
GET /api/status
```

## 使用说明

1. 首次使用点击"初始化数据"按钮，系统自动采集英雄数据
2. 选择你的楼层位置（1-10楼）
3. 添加队友已选英雄
4. 添加对方已选英雄
5. 添加已禁用英雄
6. 点击"开始分析"获取推荐

## Agent架构

### Agent 1: 数据采集
- 爬取王者荣耀官网英雄数据
- 采集版本数据（胜率、登场率等）
- 生成克制关系数据

### Agent 2: 数据分析
- 计算英雄版本强度评分（T度）
- 构建克制关系图谱
- 生成阵容协同规则

### Agent 3: BP策略
- 筛选可选英雄池
- 多维度评分计算
- 生成TOP5推荐

### Agent 4: 调度中心
- 一键触发全流程
- Agent执行状态跟踪
- 错误处理和日志记录

## 开发说明

### 后端开发
- 主入口：`backend/main.py`
- Agent实现：`backend/agents/`
- 工具函数：`backend/utils/`

### 前端开发
- 主组件：`frontend/src/App.vue`
- 页面组件：`frontend/src/components/`
- 样式主题：`frontend/src/styles/theme.css`

## License

MIT
