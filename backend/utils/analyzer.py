import json
import os
from typing import Dict, List, Tuple

class Analyzer:
    """数据分析工具 - 负责英雄数据深度分析"""

    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
        self.data_dir = data_dir

    def calculate_tier_score(self, win_rate: float, pick_rate: float, ban_rate: float) -> float:
        """
        计算英雄综合评分
        综合评分 = 胜率×0.5 + 登场率×0.3 + 禁用率×0.2
        """
        score = win_rate * 0.5 + pick_rate * 0.3 + ban_rate * 0.2
        return round(score * 100, 2)

    def get_tier(self, score: float, all_scores: List[float]) -> str:
        """
        根据评分获取T度
        T0：综合评分前10%
        T1：综合评分10%-30%
        T2：综合评分30%-60%
        T3：综合评分60%以后
        """
        sorted_scores = sorted(all_scores, reverse=True)
        total = len(sorted_scores)
        rank = sorted_scores.index(score) + 1

        if rank <= total * 0.1:
            return "T0"
        elif rank <= total * 0.3:
            return "T1"
        elif rank <= total * 0.6:
            return "T2"
        else:
            return "T3"

    def analyze_hero_scores(self) -> Dict:
        """分析英雄评分"""
        meta_path = os.path.join(self.data_dir, 'meta_data.json')
        with open(meta_path, 'r', encoding='utf-8') as f:
            meta_data = json.load(f)

        heroes = meta_data['heroes']
        scores = []

        for hero in heroes:
            score = self.calculate_tier_score(
                hero['win_rate'],
                hero['pick_rate'],
                hero['ban_rate']
            )
            scores.append(score)

        result = {"heroes": []}

        for i, hero in enumerate(heroes):
            tier = self.get_tier(scores[i], scores)
            result["heroes"].append({
                "id": hero['id'],
                "name": hero['name'],
                "tier": tier,
                "score": scores[i]
            })

        output_path = os.path.join(self.data_dir, 'hero_scores.json')
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"英雄评分已保存到 {output_path}")
        return result

    def analyze_counter_graph(self) -> Dict:
        """分析克制关系图谱"""
        counters_path = os.path.join(self.data_dir, 'counters.json')
        with open(counters_path, 'r', encoding='utf-8') as f:
            counters_data = json.load(f)

        graph = {}

        for counter in counters_data['counters']:
            hero_a = counter['hero_a']
            hero_b = counter['hero_b']
            win_rate = counter['win_rate_a']

            if hero_a not in graph:
                graph[hero_a] = {"strong_against": [], "weak_against": []}

            if win_rate > 0.55:
                graph[hero_a]["strong_against"].append(hero_b)
            elif win_rate < 0.45:
                graph[hero_a]["weak_against"].append(hero_b)

        result = {"graph": graph}

        output_path = os.path.join(self.data_dir, 'counter_graph.json')
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"克制关系图已保存到 {output_path}")
        return result

    def generate_synergy_rules(self) -> Dict:
        """生成阵容协同规则"""
        heroes_path = os.path.join(self.data_dir, 'heroes.json')
        with open(heroes_path, 'r', encoding='utf-8') as f:
            heroes_data = json.load(f)

        role_synergy = {
            "坦克": ["射手", "法师"],
            "战士": ["法师", "射手"],
            "刺客": ["坦克", "辅助"],
            "法师": ["坦克", "战士"],
            "射手": ["坦克", "辅助"],
            "辅助": ["射手", "法师"]
        }

        rules = []
        for tank_role, synergizes_with in role_synergy.items():
            rule = {
                "condition": f"team_has_{tank_role}",
                "synergy_roles": synergizes_with,
                "reason": f"{tank_role}与{'、'.join(synergizes_with)}形成良好配合"
            }
            rules.append(rule)

        result = {"rules": rules}

        output_path = os.path.join(self.data_dir, 'synergy_rules.json')
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"阵容协同规则已保存到 {output_path}")
        return result

    def run(self):
        """运行分析流程"""
        print("=" * 50)
        print("数据分析工具开始运行")
        print("=" * 50)

        self.analyze_hero_scores()
        self.analyze_counter_graph()
        self.generate_synergy_rules()

        print("=" * 50)
        print("数据分析工具运行完成")
        print("=" * 50)


def test_analyzer():
    """测试分析工具"""
    analyzer = Analyzer()
    analyzer.run()


if __name__ == "__main__":
    test_analyzer()
