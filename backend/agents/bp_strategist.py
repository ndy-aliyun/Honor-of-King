import json
import os
import sys
from typing import Dict, List

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class BPStrategistAgent:
    """BP策略Agent - 负责生成推荐建议"""

    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
        self.data_dir = data_dir
        self.hero_scores = {}
        self.counter_graph = {}
        self.synergy_rules = []
        self.load_data()

    def load_data(self):
        """加载分析数据"""
        scores_path = os.path.join(self.data_dir, 'hero_scores.json')
        if os.path.exists(scores_path):
            with open(scores_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for hero in data['heroes']:
                    self.hero_scores[hero['name']] = hero

        counter_path = os.path.join(self.data_dir, 'counter_graph.json')
        if os.path.exists(counter_path):
            with open(counter_path, 'r', encoding='utf-8') as f:
                self.counter_graph = json.load(f)['graph']

        synergy_path = os.path.join(self.data_dir, 'synergy_rules.json')
        if os.path.exists(synergy_path):
            with open(synergy_path, 'r', encoding='utf-8') as f:
                self.synergy_rules = json.load(f)['rules']

    def get_available_heroes(self, team_picks: List[str], enemy_picks: List[str], banned: List[str]) -> List[str]:
        """获取可选英雄池"""
        all_heroes = list(self.hero_scores.keys())
        unavailable = set(team_picks + enemy_picks + banned)
        return [h for h in all_heroes if h not in unavailable]

    def calculate_counter_score(self, hero: str, enemy_picks: List[str]) -> float:
        """计算克制对方英雄的评分"""
        if not enemy_picks or hero not in self.counter_graph:
            return 50.0

        total_score = 0
        count = 0

        for enemy in enemy_picks:
            if enemy in self.counter_graph.get(hero, {}).get('strong_against', []):
                total_score += 80
                count += 1
            elif enemy in self.counter_graph.get(hero, {}).get('weak_against', []):
                total_score += 20
                count += 1
            else:
                total_score += 50
                count += 1

        return total_score / count if count > 0 else 50.0

    def calculate_synergy_score(self, hero: str, team_picks: List[str]) -> float:
        """计算阵容协同评分"""
        if not team_picks:
            return 50.0

        hero_role = self.get_hero_role(hero)
        team_roles = [self.get_hero_role(h) for h in team_picks if h in self.hero_scores]

        synergy_bonus = 0
        for rule in self.synergy_rules:
            condition = rule['condition']
            if condition.replace('team_has_', '') in team_roles:
                if hero_role in rule.get('synergy_roles', []):
                    synergy_bonus += 10

        return min(100, 50 + synergy_bonus)

    def get_hero_role(self, hero_name: str) -> str:
        """获取英雄定位"""
        role_map = {
            "坦克": ["张飞", "牛魔", "廉颇", "白起", "项羽", "刘禅", "盾山", "猪八戒", "盘古"],
            "战士": ["吕布", "花木兰", "关羽", "老夫子", "达摩", "曹操", "典韦", "夏侯惇", "狂铁", "李信", "孙策"],
            "刺客": ["李白", "韩信", "兰陵王", "阿轲", "赵云", "孙悟空", "露娜", "橘右京", "娜可露露", "百里玄策", "裴擒虎", "元歌"],
            "法师": ["小乔", "安琪拉", "王昭君", "妲己", "甄姬", "貂蝉", "诸葛亮", "高渐离", "周瑜", "扁鹊", "张良", "不知火舞", "嬴政", "武则天", "沈梦溪", "上官婉儿", "嫦娥", "司马懿", "弈星", "米莱狄", "女娲", "杨玉环", "干将莫邪", "姜子牙"],
            "射手": ["鲁班七号", "后羿", "孙尚香", "狄仁杰", "马可波罗", "黄忠", "虞姬", "李元芳", "成吉思汗", "公孙离", "百里守约", "伽罗"],
            "辅助": ["庄周", "大乔", "鬼谷子", "太乙真人", "蔡文姬", "明世隐", "孙膑", "瑶", "东皇太一", "钟馗", "刘邦"]
        }

        for role, heroes in role_map.items():
            if hero_name in heroes:
                return role
        return "未知"

    def generate_recommendations(self, floor: int, position: str, team_picks: List[str], enemy_picks: List[str], banned: List[str], top_n: int = 5) -> Dict:
        """生成BP推荐"""
        available = self.get_available_heroes(team_picks, enemy_picks, banned)

        # 如果指定了位置，只推荐该位置的英雄
        if position:
            available = [h for h in available if self.get_hero_lane(h) == position]

        scored_heroes = []
        for hero in available:
            hero_info = self.hero_scores.get(hero, {})
            tier_score = hero_info.get('score', 50)
            counter_score = self.calculate_counter_score(hero, enemy_picks)
            synergy_score = self.calculate_synergy_score(hero, team_picks)

            total_score = tier_score * 0.3 + counter_score * 0.4 + synergy_score * 0.3

            reasons = []
            tier = hero_info.get('tier', 'T2')
            reasons.append(f"版本{tier}强度")

            # 详细克制分析
            if enemy_picks:
                strong_against = []
                weak_against = []
                for enemy in enemy_picks:
                    enemy_counter = self.calculate_counter_score(hero, [enemy])
                    if enemy_counter > 60:
                        strong_against.append(enemy)
                    elif enemy_counter < 40:
                        weak_against.append(enemy)

                if strong_against:
                    reasons.append(f"克制{', '.join(strong_against)}")
                if weak_against:
                    reasons.append(f"被{', '.join(weak_against)}克制")

            # 详细协同分析
            if team_picks:
                hero_role = self.get_hero_role(hero)
                team_roles = [self.get_hero_role(h) for h in team_picks if h in self.hero_scores]
                synergy_roles = []
                for rule in self.synergy_rules:
                    condition = rule['condition']
                    if condition.replace('team_has_', '') in team_roles:
                        if hero_role in rule.get('synergy_roles', []):
                            synergy_roles.append(condition.replace('team_has_', ''))

                if synergy_roles:
                    reasons.append(f"与{', '.join(synergy_roles)}英雄协同良好")

            # 位置建议
            if position:
                hero_lane = self.get_hero_lane(hero)
                if hero_lane == position:
                    reasons.append(f"适合{position}")

            scored_heroes.append({
                "hero": hero,
                "score": round(total_score, 1),
                "tier": tier,
                "reasons": reasons
            })

        scored_heroes.sort(key=lambda x: x['score'], reverse=True)

        return {
            "floor": floor,
            "position": position,
            "recommendations": scored_heroes[:top_n]
        }

    def get_hero_lane(self, hero_name: str) -> str:
        """获取英雄分路"""
        roles_path = os.path.join(self.data_dir, 'hero_roles.json')
        if os.path.exists(roles_path):
            with open(roles_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('hero_roles', {}).get(hero_name, '')
        return ''

    def run(self, floor: int, position: str, team_picks: List[str], enemy_picks: List[str], banned: List[str]):
        """运行BP策略"""
        print("=" * 50)
        print("BP策略Agent开始运行")
        print("=" * 50)

        result = self.generate_recommendations(floor, position, team_picks, enemy_picks, banned)

        print(f"\n楼层: {result['floor']}")
        print(f"位置: {result['position'] or '不限'}")
        print(f"\n推荐TOP {len(result['recommendations'])}:")
        for i, rec in enumerate(result['recommendations'], 1):
            print(f"\n{i}. {rec['hero']}")
            print(f"   评分: {rec['score']}")
            print(f"   T度: {rec['tier']}")
            print(f"   理由: {', '.join(rec['reasons'])}")

        print("=" * 50)
        print("BP策略Agent运行完成")
        print("=" * 50)

        return result


def test_bp_strategist():
    """测试BP策略Agent"""
    agent = BPStrategistAgent()
    result = agent.run(
        floor=3,
        team_picks=["小乔"],
        enemy_picks=["李白", "貂蝉"],
        banned=["大乔", "盾山"]
    )
    return result


if __name__ == "__main__":
    test_bp_strategist()
