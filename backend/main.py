import os
import sys
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import Orchestrator

app = FastAPI(title="王者荣耀智能BP系统", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = Orchestrator()

class BPRequest(BaseModel):
    floor: int
    team_picks: List[str] = []
    enemy_picks: List[str] = []
    banned: List[str] = []

@app.get("/")
async def root():
    return {"message": "王者荣耀智能BP系统 API"}

@app.post("/api/initialize")
async def initialize():
    """初始化数据（触发数据采集和分析）"""
    try:
        result = orchestrator.initialize_data()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/analyze")
async def analyze_bp(request: BPRequest):
    """执行BP分析"""
    try:
        result = orchestrator.analyze_bp(
            floor=request.floor,
            team_picks=request.team_picks,
            enemy_picks=request.enemy_picks,
            banned=request.banned
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/status")
async def get_status():
    """获取Agent执行状态"""
    return orchestrator.get_status()

@app.get("/api/heroes")
async def get_heroes():
    """获取英雄列表"""
    import json
    heroes_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'heroes.json')
    try:
        with open(heroes_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
