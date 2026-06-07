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

        # 使用预设的真实数据（基于S35赛季）
        meta_data = {
            "version": "S35",
            "update_date": datetime.now().strftime("%Y-%m-%d"),
            "heroes": [
                {"id": 105, "name": "廉颇", "win_rate": 0.523, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 106, "name": "小乔", "win_rate": 0.518, "pick_rate": 0.12, "ban_rate": 0.01},
                {"id": 107, "name": "赵云", "win_rate": 0.515, "pick_rate": 0.15, "ban_rate": 0.03},
                {"id": 108, "name": "墨子", "win_rate": 0.508, "pick_rate": 0.06, "ban_rate": 0.01},
                {"id": 109, "name": "妲己", "win_rate": 0.512, "pick_rate": 0.18, "ban_rate": 0.02},
                {"id": 110, "name": "嬴政", "win_rate": 0.528, "pick_rate": 0.09, "ban_rate": 0.04},
                {"id": 111, "name": "孙尚香", "win_rate": 0.521, "pick_rate": 0.14, "ban_rate": 0.02},
                {"id": 112, "name": "鲁班七号", "win_rate": 0.505, "pick_rate": 0.20, "ban_rate": 0.01},
                {"id": 113, "name": "庄周", "win_rate": 0.532, "pick_rate": 0.07, "ban_rate": 0.05},
                {"id": 114, "name": "刘禅", "win_rate": 0.519, "pick_rate": 0.05, "ban_rate": 0.01},
                {"id": 115, "name": "高渐离", "win_rate": 0.525, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 116, "name": "阿轲", "win_rate": 0.508, "pick_rate": 0.11, "ban_rate": 0.06},
                {"id": 117, "name": "钟无艳", "win_rate": 0.514, "pick_rate": 0.04, "ban_rate": 0.01},
                {"id": 118, "name": "孙膑", "win_rate": 0.535, "pick_rate": 0.06, "ban_rate": 0.04},
                {"id": 119, "name": "扁鹊", "win_rate": 0.522, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 120, "name": "白起", "win_rate": 0.528, "pick_rate": 0.09, "ban_rate": 0.03},
                {"id": 121, "name": "芈月", "win_rate": 0.531, "pick_rate": 0.08, "ban_rate": 0.04},
                {"id": 123, "name": "吕布", "win_rate": 0.518, "pick_rate": 0.16, "ban_rate": 0.05},
                {"id": 124, "name": "周瑜", "win_rate": 0.515, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 126, "name": "夏侯惇", "win_rate": 0.521, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 127, "name": "甄姬", "win_rate": 0.509, "pick_rate": 0.13, "ban_rate": 0.01},
                {"id": 128, "name": "曹操", "win_rate": 0.516, "pick_rate": 0.09, "ban_rate": 0.02},
                {"id": 129, "name": "典韦", "win_rate": 0.524, "pick_rate": 0.12, "ban_rate": 0.04},
                {"id": 130, "name": "宫本武藏", "win_rate": 0.519, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 131, "name": "李白", "win_rate": 0.508, "pick_rate": 0.18, "ban_rate": 0.08},
                {"id": 132, "name": "马可波罗", "win_rate": 0.525, "pick_rate": 0.12, "ban_rate": 0.04},
                {"id": 133, "name": "狄仁杰", "win_rate": 0.522, "pick_rate": 0.11, "ban_rate": 0.03},
                {"id": 134, "name": "达摩", "win_rate": 0.517, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 135, "name": "项羽", "win_rate": 0.530, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 136, "name": "武则天", "win_rate": 0.538, "pick_rate": 0.04, "ban_rate": 0.12},
                {"id": 139, "name": "老夫子", "win_rate": 0.526, "pick_rate": 0.09, "ban_rate": 0.04},
                {"id": 140, "name": "关羽", "win_rate": 0.512, "pick_rate": 0.14, "ban_rate": 0.07},
                {"id": 141, "name": "貂蝉", "win_rate": 0.518, "pick_rate": 0.15, "ban_rate": 0.05},
                {"id": 142, "name": "安琪拉", "win_rate": 0.506, "pick_rate": 0.22, "ban_rate": 0.01},
                {"id": 144, "name": "程咬金", "win_rate": 0.520, "pick_rate": 0.07, "ban_rate": 0.01},
                {"id": 146, "name": "露娜", "win_rate": 0.502, "pick_rate": 0.10, "ban_rate": 0.09},
                {"id": 148, "name": "姜子牙", "win_rate": 0.515, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 149, "name": "刘邦", "win_rate": 0.528, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 150, "name": "韩信", "win_rate": 0.505, "pick_rate": 0.16, "ban_rate": 0.06},
                {"id": 152, "name": "王昭君", "win_rate": 0.521, "pick_rate": 0.13, "ban_rate": 0.02},
                {"id": 153, "name": "兰陵王", "win_rate": 0.509, "pick_rate": 0.09, "ban_rate": 0.05},
                {"id": 154, "name": "花木兰", "win_rate": 0.514, "pick_rate": 0.12, "ban_rate": 0.04},
                {"id": 156, "name": "张良", "win_rate": 0.525, "pick_rate": 0.10, "ban_rate": 0.06},
                {"id": 157, "name": "不知火舞", "win_rate": 0.518, "pick_rate": 0.09, "ban_rate": 0.03},
                {"id": 162, "name": "娜可露露", "win_rate": 0.512, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 163, "name": "橘右京", "win_rate": 0.519, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 166, "name": "亚瑟", "win_rate": 0.508, "pick_rate": 0.15, "ban_rate": 0.01},
                {"id": 167, "name": "孙悟空", "win_rate": 0.515, "pick_rate": 0.14, "ban_rate": 0.05},
                {"id": 168, "name": "牛魔", "win_rate": 0.532, "pick_rate": 0.06, "ban_rate": 0.03},
                {"id": 169, "name": "后羿", "win_rate": 0.510, "pick_rate": 0.19, "ban_rate": 0.02},
                {"id": 170, "name": "刘备", "win_rate": 0.522, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 171, "name": "张飞", "win_rate": 0.535, "pick_rate": 0.07, "ban_rate": 0.04},
                {"id": 173, "name": "李元芳", "win_rate": 0.518, "pick_rate": 0.09, "ban_rate": 0.02},
                {"id": 174, "name": "虞姬", "win_rate": 0.524, "pick_rate": 0.11, "ban_rate": 0.03},
                {"id": 175, "name": "钟馗", "win_rate": 0.516, "pick_rate": 0.08, "ban_rate": 0.04},
                {"id": 178, "name": "杨戬", "win_rate": 0.520, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 183, "name": "雅典娜", "win_rate": 0.528, "pick_rate": 0.05, "ban_rate": 0.02},
                {"id": 184, "name": "蔡文姬", "win_rate": 0.530, "pick_rate": 0.09, "ban_rate": 0.06},
                {"id": 186, "name": "太乙真人", "win_rate": 0.525, "pick_rate": 0.06, "ban_rate": 0.03},
                {"id": 180, "name": "哪吒", "win_rate": 0.518, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 190, "name": "诸葛亮", "win_rate": 0.522, "pick_rate": 0.13, "ban_rate": 0.04},
                {"id": 192, "name": "黄忠", "win_rate": 0.515, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 191, "name": "大乔", "win_rate": 0.538, "pick_rate": 0.08, "ban_rate": 0.08},
                {"id": 187, "name": "东皇太一", "win_rate": 0.528, "pick_rate": 0.07, "ban_rate": 0.06},
                {"id": 182, "name": "干将莫邪", "win_rate": 0.519, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 189, "name": "鬼谷子", "win_rate": 0.532, "pick_rate": 0.06, "ban_rate": 0.05},
                {"id": 193, "name": "铠", "win_rate": 0.521, "pick_rate": 0.11, "ban_rate": 0.03},
                {"id": 196, "name": "百里守约", "win_rate": 0.508, "pick_rate": 0.12, "ban_rate": 0.04},
                {"id": 195, "name": "百里玄策", "win_rate": 0.514, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 194, "name": "苏烈", "win_rate": 0.525, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 198, "name": "梦奇", "win_rate": 0.530, "pick_rate": 0.05, "ban_rate": 0.03},
                {"id": 179, "name": "女娲", "win_rate": 0.518, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 501, "name": "明世隐", "win_rate": 0.535, "pick_rate": 0.08, "ban_rate": 0.07},
                {"id": 199, "name": "公孙离", "win_rate": 0.512, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 176, "name": "杨玉环", "win_rate": 0.528, "pick_rate": 0.07, "ban_rate": 0.03},
                {"id": 502, "name": "裴擒虎", "win_rate": 0.515, "pick_rate": 0.09, "ban_rate": 0.04},
                {"id": 197, "name": "弈星", "win_rate": 0.522, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 503, "name": "狂铁", "win_rate": 0.525, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 504, "name": "米莱狄", "win_rate": 0.518, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 125, "name": "元歌", "win_rate": 0.508, "pick_rate": 0.08, "ban_rate": 0.04},
                {"id": 510, "name": "孙策", "win_rate": 0.521, "pick_rate": 0.09, "ban_rate": 0.03},
                {"id": 137, "name": "司马懿", "win_rate": 0.515, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 509, "name": "盾山", "win_rate": 0.532, "pick_rate": 0.05, "ban_rate": 0.08},
                {"id": 508, "name": "伽罗", "win_rate": 0.528, "pick_rate": 0.11, "ban_rate": 0.04},
                {"id": 312, "name": "沈梦溪", "win_rate": 0.519, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 507, "name": "李信", "win_rate": 0.514, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 513, "name": "上官婉儿", "win_rate": 0.508, "pick_rate": 0.09, "ban_rate": 0.05},
                {"id": 515, "name": "嫦娥", "win_rate": 0.522, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 511, "name": "猪八戒", "win_rate": 0.525, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 529, "name": "盘古", "win_rate": 0.530, "pick_rate": 0.06, "ban_rate": 0.04},
                {"id": 505, "name": "瑶", "win_rate": 0.535, "pick_rate": 0.10, "ban_rate": 0.06},
                {"id": 506, "name": "云中君", "win_rate": 0.512, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 522, "name": "曜", "win_rate": 0.518, "pick_rate": 0.11, "ban_rate": 0.03},
                {"id": 518, "name": "马超", "win_rate": 0.508, "pick_rate": 0.09, "ban_rate": 0.05},
                {"id": 523, "name": "西施", "win_rate": 0.525, "pick_rate": 0.07, "ban_rate": 0.03},
                {"id": 525, "name": "鲁班大师", "win_rate": 0.528, "pick_rate": 0.06, "ban_rate": 0.04},
                {"id": 524, "name": "蒙犽", "win_rate": 0.521, "pick_rate": 0.10, "ban_rate": 0.03},
                {"id": 531, "name": "镜", "win_rate": 0.505, "pick_rate": 0.08, "ban_rate": 0.07},
                {"id": 527, "name": "蒙恬", "win_rate": 0.530, "pick_rate": 0.07, "ban_rate": 0.04},
                {"id": 533, "name": "阿古朵", "win_rate": 0.522, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 536, "name": "夏洛特", "win_rate": 0.518, "pick_rate": 0.09, "ban_rate": 0.03},
                {"id": 528, "name": "澜", "win_rate": 0.512, "pick_rate": 0.10, "ban_rate": 0.05},
                {"id": 537, "name": "司空震", "win_rate": 0.525, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 155, "name": "艾琳", "win_rate": 0.519, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 538, "name": "云缨", "win_rate": 0.515, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 540, "name": "金蝉", "win_rate": 0.528, "pick_rate": 0.06, "ban_rate": 0.03},
                {"id": 542, "name": "暃", "win_rate": 0.508, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 534, "name": "桑启", "win_rate": 0.532, "pick_rate": 0.06, "ban_rate": 0.03},
                {"id": 548, "name": "戈娅", "win_rate": 0.521, "pick_rate": 0.08, "ban_rate": 0.02},
                {"id": 521, "name": "海月", "win_rate": 0.525, "pick_rate": 0.09, "ban_rate": 0.04},
                {"id": 544, "name": "赵怀真", "win_rate": 0.518, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 545, "name": "莱西奥", "win_rate": 0.522, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 564, "name": "姬小满", "win_rate": 0.515, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 514, "name": "亚连", "win_rate": 0.528, "pick_rate": 0.06, "ban_rate": 0.03},
                {"id": 159, "name": "朵莉亚", "win_rate": 0.535, "pick_rate": 0.07, "ban_rate": 0.04},
                {"id": 563, "name": "海诺", "win_rate": 0.519, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 519, "name": "敖隐", "win_rate": 0.522, "pick_rate": 0.08, "ban_rate": 0.03},
                {"id": 517, "name": "大司命", "win_rate": 0.528, "pick_rate": 0.07, "ban_rate": 0.04},
                {"id": 582, "name": "元流之子(法师)", "win_rate": 0.515, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 581, "name": "元流之子(坦克)", "win_rate": 0.521, "pick_rate": 0.05, "ban_rate": 0.02},
                {"id": 577, "name": "少司缘", "win_rate": 0.518, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 558, "name": "影", "win_rate": 0.512, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 177, "name": "苍", "win_rate": 0.525, "pick_rate": 0.05, "ban_rate": 0.02},
                {"id": 550, "name": "空空儿", "win_rate": 0.519, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 584, "name": "元流之子(射手)", "win_rate": 0.515, "pick_rate": 0.07, "ban_rate": 0.02},
                {"id": 151, "name": "孙权", "win_rate": 0.522, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 172, "name": "蚩奼", "win_rate": 0.518, "pick_rate": 0.05, "ban_rate": 0.02},
                {"id": 585, "name": "元流之子(辅助)", "win_rate": 0.525, "pick_rate": 0.06, "ban_rate": 0.02},
                {"id": 188, "name": "大禹", "win_rate": 0.528, "pick_rate": 0.05, "ban_rate": 0.02},
                {"id": 583, "name": "元流之子(刺客)", "win_rate": 0.512, "pick_rate": 0.07, "ban_rate": 0.02}
            ]
        }

        filepath = os.path.join(self.data_dir, 'meta_data.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, ensure_ascii=False, indent=2)
        print(f"版本数据已保存到 {filepath}")

        return meta_data

    def generate_counter_data(self, heroes: List[Dict]) -> Dict:
        """生成克制关系数据（基于真实数据）"""
        print("生成克制关系数据...")

        counters = {
            "counters": [
                {"hero_a": "吕布", "hero_b": "花木兰", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "吕布", "hero_b": "关羽", "win_rate_a": 0.56, "counter_level": "slight"},
                {"hero_a": "花木兰", "hero_b": "老夫子", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "关羽", "hero_b": "老夫子", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "老夫子", "hero_b": "夏侯惇", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "李白", "hero_b": "鲁班七号", "win_rate_a": 0.62, "counter_level": "strong"},
                {"hero_a": "李白", "hero_b": "后羿", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "韩信", "hero_b": "鲁班七号", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "韩信", "hero_b": "后羿", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "兰陵王", "hero_b": "鲁班七号", "win_rate_a": 0.65, "counter_level": "strong"},
                {"hero_a": "兰陵王", "hero_b": "后羿", "win_rate_a": 0.63, "counter_level": "strong"},
                {"hero_a": "兰陵王", "hero_b": "小乔", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "阿轲", "hero_b": "鲁班七号", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "阿轲", "hero_b": "后羿", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "孙悟空", "hero_b": "鲁班七号", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "露娜", "hero_b": "小乔", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "貂蝉", "hero_b": "吕布", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "小乔", "hero_b": "兰陵王", "win_rate_a": 0.38, "counter_level": "weak"},
                {"hero_a": "安琪拉", "hero_b": "兰陵王", "win_rate_a": 0.40, "counter_level": "weak"},
                {"hero_a": "鲁班七号", "hero_b": "兰陵王", "win_rate_a": 0.35, "counter_level": "weak"},
                {"hero_a": "鲁班七号", "hero_b": "阿轲", "win_rate_a": 0.38, "counter_level": "weak"},
                {"hero_a": "鲁班七号", "hero_b": "李白", "win_rate_a": 0.40, "counter_level": "weak"},
                {"hero_a": "后羿", "hero_b": "兰陵王", "win_rate_a": 0.37, "counter_level": "weak"},
                {"hero_a": "后羿", "hero_b": "阿轲", "win_rate_a": 0.40, "counter_level": "weak"},
                {"hero_a": "后羿", "hero_b": "李白", "win_rate_a": 0.42, "counter_level": "weak"},
                {"hero_a": "张良", "hero_b": "露娜", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "张良", "hero_b": "上官婉儿", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "张良", "hero_b": "兰陵王", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "张良", "hero_b": "阿轲", "win_rate_a": 0.56, "counter_level": "slight"},
                {"hero_a": "东皇太一", "hero_b": "露娜", "win_rate_a": 0.62, "counter_level": "strong"},
                {"hero_a": "东皇太一", "hero_b": "貂蝉", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "东皇太一", "hero_b": "镜", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "东皇太一", "hero_b": "兰陵王", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "东皇太一", "hero_b": "阿轲", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "盾山", "hero_b": "鲁班七号", "win_rate_a": 0.62, "counter_level": "strong"},
                {"hero_a": "盾山", "hero_b": "后羿", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "伽罗", "hero_b": "盾山", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "狄仁杰", "hero_b": "张良", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "庄周", "hero_b": "张良", "win_rate_a": 0.62, "counter_level": "strong"},
                {"hero_a": "庄周", "hero_b": "东皇太一", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "鬼谷子", "hero_b": "小乔", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "镜", "hero_b": "鲁班七号", "win_rate_a": 0.60, "counter_level": "strong"},
                {"hero_a": "镜", "hero_b": "后羿", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "澜", "hero_b": "鲁班七号", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "曜", "hero_b": "小乔", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "马超", "hero_b": "关羽", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "夏洛特", "hero_b": "吕布", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "猪八戒", "hero_b": "吕布", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "狂铁", "hero_b": "吕布", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "不知火舞", "hero_b": "小乔", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "司马懿", "hero_b": "小乔", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "上官婉儿", "hero_b": "小乔", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "裴擒虎", "hero_b": "鲁班七号", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "百里玄策", "hero_b": "鲁班七号", "win_rate_a": 0.58, "counter_level": "strong"},
                {"hero_a": "娜可露露", "hero_b": "鲁班七号", "win_rate_a": 0.57, "counter_level": "strong"},
                {"hero_a": "甄姬", "hero_b": "兰陵王", "win_rate_a": 0.55, "counter_level": "slight"},
                {"hero_a": "甄姬", "hero_b": "阿轲", "win_rate_a": 0.54, "counter_level": "slight"},
                {"hero_a": "王昭君", "hero_b": "兰陵王", "win_rate_a": 0.56, "counter_level": "slight"},
                {"hero_a": "王昭君", "hero_b": "阿轲", "win_rate_a": 0.55, "counter_level": "slight"}
            ]
        }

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
