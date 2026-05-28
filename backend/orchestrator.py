import os
import sys
import json
from typing import Dict, List
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.data_collector import DataCollectorAgent
from agents.data_analyzer import DataAnalyzerAgent
from agents.bp_strategist import BPStrategistAgent

class Orchestrator:
    """Agent调度中心 - 负责串联所有Agent"""

    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
        self.data_dir = data_dir
        self.status = {
            "data_collection": "pending",
            "data_analysis": "pending",
            "bp_strategy": "pending"
        }
        self.collector = DataCollectorAgent(data_dir)
        self.analyzer = DataAnalyzerAgent(data_dir)
        self.strategist = BPStrategistAgent(data_dir)

    def initialize_data(self) -> Dict:
        """初始化数据（一键触发数据采集和分析）"""
        print("=" * 60)
        print("开始初始化数据")
        print("=" * 60)

        try:
            self.status["data_collection"] = "running"
            print("\n[1/2] 数据采集Agent...")
            self.collector.run()
            self.status["data_collection"] = "completed"
        except Exception as e:
            self.status["data_collection"] = "failed"
            print(f"数据采集失败: {e}")
            return {"status": "error", "message": str(e)}

        try:
            self.status["data_analysis"] = "running"
            print("\n[2/2] 数据分析Agent...")
            self.analyzer.run()
            self.status["data_analysis"] = "completed"
        except Exception as e:
            self.status["data_analysis"] = "failed"
            print(f"数据分析失败: {e}")
            return {"status": "error", "message": str(e)}

        print("\n" + "=" * 60)
        print("数据初始化完成!")
        print("=" * 60)

        self.strategist.load_data()

        return {
            "status": "success",
            "message": "数据初始化完成",
            "timestamp": datetime.now().isoformat()
        }

    def analyze_bp(self, floor: int, team_picks: List[str], enemy_picks: List[str], banned: List[str]) -> Dict:
        """执行BP分析"""
        print("=" * 60)
        print("开始BP分析")
        print("=" * 60)

        self.status["bp_strategy"] = "running"

        try:
            result = self.strategist.run(floor, team_picks, enemy_picks, banned)
            self.status["bp_strategy"] = "completed"
        except Exception as e:
            self.status["bp_strategy"] = "failed"
            print(f"BP分析失败: {e}")
            return {"status": "error", "message": str(e)}

        print("\n" + "=" * 60)
        print("BP分析完成!")
        print("=" * 60)

        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }

    def get_status(self) -> Dict:
        """获取Agent执行状态"""
        return {
            "status": self.status,
            "timestamp": datetime.now().isoformat()
        }


def test_orchestrator():
    """测试调度器"""
    orchestrator = Orchestrator()

    print("\n测试初始化数据...")
    init_result = orchestrator.initialize_data()
    print(f"初始化结果: {init_result['status']}")

    print("\n测试BP分析...")
    bp_result = orchestrator.analyze_bp(
        floor=3,
        team_picks=["小乔"],
        enemy_picks=["李白", "貂蝉"],
        banned=["大乔", "盾山"]
    )
    print(f"BP分析结果: {bp_result['status']}")

    if bp_result['status'] == 'success':
        print("\n推荐结果:")
        for i, rec in enumerate(bp_result['data']['recommendations'], 1):
            print(f"{i}. {rec['hero']} - 评分: {rec['score']}")


if __name__ == "__main__":
    test_orchestrator()
