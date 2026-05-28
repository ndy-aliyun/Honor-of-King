import json
import os
from typing import Dict, List
from datetime import datetime

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.crawler import Crawler

class DataCollectorAgent:
    """数据采集Agent - 负责爬取英雄数据"""

    def __init__(self, data_dir: str = None):
        self.crawler = Crawler()
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)

    def collect_hero_list(self) -> List[Dict]:
        """采集英雄列表"""
        print("开始采集英雄列表...")
        heroes = self.crawler.get_hero_list()
        print(f"采集到 {len(heroes)} 个英雄")
        return heroes

    def save_heroes(self, heroes: List[Dict]):
        """保存英雄数据"""
        filepath = os.path.join(self.data_dir, 'heroes.json')
        data = {
            "count": len(heroes),
            "update_time": datetime.now().isoformat(),
            "heroes": heroes
        }
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"英雄数据已保存到 {filepath}")

    def collect_meta_data(self) -> Dict:
        """采集版本数据（胜率、登场率等）"""
        print("开始采集版本数据...")
        api_data = self.crawler.get_hero_stats_from_api()

        meta_data = {
            "version": "S35",
            "update_date": datetime.now().strftime("%Y-%m-%d"),
            "heroes": []
        }

        for hero in api_data:
            hero_meta = {
                "id": hero.get('ename', 0),
                "name": hero.get('cname', ''),
                "win_rate": 0.5,
                "pick_rate": 0.1,
                "ban_rate": 0.05
            }
            meta_data["heroes"].append(hero_meta)

        filepath = os.path.join(self.data_dir, 'meta_data.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, ensure_ascii=False, indent=2)
        print(f"版本数据已保存到 {filepath}")

        return meta_data

    def generate_counter_data(self, heroes: List[Dict]) -> Dict:
        """生成克制关系数据（基于模拟数据）"""
        print("生成克制关系数据...")

        counters = {
            "counters": []
        }

        hero_names = [h['name'] for h in heroes[:20]]

        for i, hero_a in enumerate(hero_names):
            for j, hero_b in enumerate(hero_names):
                if i != j:
                    counter = {
                        "hero_a": hero_a,
                        "hero_b": hero_b,
                        "win_rate_a": 0.5,
                        "counter_level": "even"
                    }
                    counters["counters"].append(counter)

        filepath = os.path.join(self.data_dir, 'counters.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(counters, f, ensure_ascii=False, indent=2)
        print(f"克制关系数据已保存到 {filepath}")

        return counters

    def run(self):
        """运行数据采集流程"""
        print("=" * 50)
        print("数据采集Agent开始运行")
        print("=" * 50)

        heroes = self.collect_hero_list()
        if heroes:
            self.save_heroes(heroes)
            self.collect_meta_data()
            self.generate_counter_data(heroes)

        print("=" * 50)
        print("数据采集Agent运行完成")
        print("=" * 50)

        return heroes


def test_collector():
    """测试数据采集Agent"""
    collector = DataCollectorAgent()
    collector.run()


if __name__ == "__main__":
    test_collector()
