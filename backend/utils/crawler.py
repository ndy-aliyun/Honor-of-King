import requests
from bs4 import BeautifulSoup
import json
import time
import random
from typing import Optional, Dict, List

class Crawler:
    """王者荣耀数据爬虫工具"""

    def __init__(self):
        self.base_url = "https://pvp.qq.com"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def fetch_page(self, url: str, max_retries: int = 3, delay: float = 1.0) -> Optional[str]:
        """获取网页内容，带重试机制"""
        for attempt in range(max_retries):
            try:
                time.sleep(delay + random.uniform(0, 1))
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                response.encoding = response.apparent_encoding
                return response.text
            except requests.RequestException as e:
                print(f"请求失败 (尝试 {attempt + 1}/{max_retries}): {e}")
                if attempt == max_retries - 1:
                    return None
        return None

    def get_hero_list(self) -> List[Dict]:
        """获取英雄列表"""
        url = f"{self.base_url}/web201605/herolist.shtml"
        html = self.fetch_page(url)
        if not html:
            return []

        soup = BeautifulSoup(html, 'html.parser')
        heroes = []

        hero_items = soup.select('.herolist li a')
        for item in hero_items:
            hero = {
                "name": item.get_text(strip=True),
                "url": item.get('href', ''),
            }
            heroes.append(hero)

        return heroes

    def get_hero_detail(self, hero_url: str) -> Dict:
        """获取英雄详情"""
        if not hero_url.startswith('http'):
            hero_url = f"{self.base_url}{hero_url}"

        html = self.fetch_page(hero_url)
        if not html:
            return {}

        soup = BeautifulSoup(html, 'html.parser')

        hero_info = {}

        name_tag = soup.select_one('.hero-name')
        if name_tag:
            hero_info['name'] = name_tag.get_text(strip=True)

        role_tag = soup.select_one('.hero-role')
        if role_tag:
            hero_info['role'] = role_tag.get_text(strip=True)

        skills = []
        skill_tags = soup.select('.skill-item .skill-name')
        for skill in skill_tags:
            skills.append(skill.get_text(strip=True))
        hero_info['skills'] = skills

        return hero_info

    def get_hero_stats_from_api(self) -> List[Dict]:
        """从API获取英雄统计数据（胜率、登场率等）"""
        api_url = "https://pvp.qq.com/web201605/js/herolist.json"
        html = self.fetch_page(api_url)
        if not html:
            return []

        try:
            data = json.loads(html)
            return data
        except json.JSONDecodeError:
            return []


def test_crawler():
    """测试爬虫功能"""
    crawler = Crawler()

    print("测试获取英雄列表...")
    heroes = crawler.get_hero_list()
    print(f"获取到 {len(heroes)} 个英雄")

    if heroes:
        print(f"前5个英雄: {[h['name'] for h in heroes[:5]]}")

    return heroes


if __name__ == "__main__":
    test_crawler()
