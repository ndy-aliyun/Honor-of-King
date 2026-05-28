import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.analyzer import Analyzer

class DataAnalyzerAgent:
    """数据分析Agent - 负责调用分析工具处理采集数据"""

    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
        self.data_dir = data_dir
        self.analyzer = Analyzer(data_dir)

    def validate_data(self) -> bool:
        """验证数据文件是否存在"""
        required_files = ['heroes.json', 'meta_data.json', 'counters.json']
        for file in required_files:
            filepath = os.path.join(self.data_dir, file)
            if not os.path.exists(filepath):
                print(f"错误: 缺少数据文件 {file}")
                return False
        return True

    def analyze_hero_scores(self):
        """分析英雄评分"""
        print("分析英雄评分...")
        result = self.analyzer.analyze_hero_scores()
        print(f"完成，共分析 {len(result['heroes'])} 个英雄")
        return result

    def analyze_counter_graph(self):
        """分析克制关系图"""
        print("分析克制关系图...")
        result = self.analyzer.analyze_counter_graph()
        print(f"完成，共 {len(result['graph'])} 个英雄的克制关系")
        return result

    def generate_synergy_rules(self):
        """生成阵容协同规则"""
        print("生成阵容协同规则...")
        result = self.analyzer.generate_synergy_rules()
        print(f"完成，共 {len(result['rules'])} 条规则")
        return result

    def run(self):
        """运行数据分析流程"""
        print("=" * 50)
        print("数据分析Agent开始运行")
        print("=" * 50)

        if not self.validate_data():
            print("数据验证失败，请先运行数据采集Agent")
            return

        self.analyze_hero_scores()
        self.analyze_counter_graph()
        self.generate_synergy_rules()

        print("=" * 50)
        print("数据分析Agent运行完成")
        print("=" * 50)


def test_analyzer_agent():
    """测试数据分析Agent"""
    agent = DataAnalyzerAgent()
    agent.run()


if __name__ == "__main__":
    test_analyzer_agent()
