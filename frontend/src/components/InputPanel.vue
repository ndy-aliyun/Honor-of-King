<template>
  <div class="input-panel">
    <h2 class="panel-title">BP信息输入</h2>

    <div class="form-group">
      <label class="form-label">楼层位置</label>
      <select v-model="floor" class="form-select">
        <option v-for="n in 5" :key="n" :value="n">{{ n }}楼</option>
      </select>
    </div>

    <div class="form-group">
      <label class="form-label">你的位置</label>
      <div class="position-buttons">
        <button
          v-for="pos in positions"
          :key="pos"
          @click="position = pos"
          :class="['btn-position', { active: position === pos }]"
        >
          {{ pos }}
        </button>
      </div>
    </div>

    <div class="form-group">
      <label class="form-label">队友已选英雄</label>
      <div class="hero-tags">
        <span v-for="(hero, index) in teamPicks" :key="'team-'+index" class="tag tag-team">
          {{ hero }}
          <button @click="removeTeamPick(index)" class="tag-remove">×</button>
        </span>
      </div>
      <div class="hero-input-row">
        <div class="hero-select-wrapper">
          <input
            v-model="teamSearch"
            class="form-input hero-search"
            placeholder="搜索英雄..."
            @focus="showTeamDropdown = true"
            @blur="hideDropdown('team')"
          />
          <div v-if="showTeamDropdown && filteredTeamHeroes.length > 0" class="hero-dropdown">
            <div
              v-for="hero in filteredTeamHeroes"
              :key="hero"
              @mousedown="selectTeamHero(hero)"
              class="hero-dropdown-item"
            >
              {{ hero }}
              <span class="hero-lane">{{ getHeroLane(hero) }}</span>
            </div>
          </div>
        </div>
        <button @click="addTeamPick" class="btn btn-add" :disabled="!newTeamHero">添加</button>
      </div>
    </div>

    <div class="form-group">
      <label class="form-label">对方已选英雄</label>
      <div class="hero-tags">
        <span v-for="(hero, index) in enemyPicks" :key="'enemy-'+index" class="tag tag-enemy">
          {{ hero }}
          <button @click="removeEnemyPick(index)" class="tag-remove">×</button>
        </span>
      </div>
      <div class="hero-input-row">
        <div class="hero-select-wrapper">
          <input
            v-model="enemySearch"
            class="form-input hero-search"
            placeholder="搜索英雄..."
            @focus="showEnemyDropdown = true"
            @blur="hideDropdown('enemy')"
          />
          <div v-if="showEnemyDropdown && filteredEnemyHeroes.length > 0" class="hero-dropdown">
            <div
              v-for="hero in filteredEnemyHeroes"
              :key="hero"
              @mousedown="selectEnemyHero(hero)"
              class="hero-dropdown-item"
            >
              {{ hero }}
              <span class="hero-lane">{{ getHeroLane(hero) }}</span>
            </div>
          </div>
        </div>
        <button @click="addEnemyPick" class="btn btn-add" :disabled="!newEnemyHero">添加</button>
      </div>
    </div>

    <div class="form-group">
      <label class="form-label">已禁用英雄</label>
      <div class="hero-tags">
        <span v-for="(hero, index) in banned" :key="'banned-'+index" class="tag tag-banned">
          {{ hero }}
          <button @click="removeBanned(index)" class="tag-remove">×</button>
        </span>
      </div>
      <div class="hero-input-row">
        <div class="hero-select-wrapper">
          <input
            v-model="bannedSearch"
            class="form-input hero-search"
            placeholder="搜索英雄..."
            @focus="showBannedDropdown = true"
            @blur="hideDropdown('banned')"
          />
          <div v-if="showBannedDropdown && filteredBannedHeroes.length > 0" class="hero-dropdown">
            <div
              v-for="hero in filteredBannedHeroes"
              :key="hero"
              @mousedown="selectBannedHero(hero)"
              class="hero-dropdown-item"
            >
              {{ hero }}
              <span class="hero-lane">{{ getHeroLane(hero) }}</span>
            </div>
          </div>
        </div>
        <button @click="addBanned" class="btn btn-add" :disabled="!newBannedHero">添加</button>
      </div>
    </div>

    <button @click="analyze" class="btn btn-analyze" :disabled="analyzing">
      {{ analyzing ? '分析中...' : '开始分析' }}
    </button>
  </div>
</template>

<script>
export default {
  name: 'InputPanel',
  props: {
    heroes: {
      type: Array,
      default: () => []
    },
    heroRoles: {
      type: Object,
      default: () => ({})
    },
    analyzing: {
      type: Boolean,
      default: false
    }
  },
  data() {
    return {
      floor: 3,
      position: '',
      teamPicks: [],
      enemyPicks: [],
      banned: [],
      newTeamHero: '',
      newEnemyHero: '',
      newBannedHero: '',
      teamSearch: '',
      enemySearch: '',
      bannedSearch: '',
      showTeamDropdown: false,
      showEnemyDropdown: false,
      showBannedDropdown: false,
      positions: ['对抗路', '中路', '发育路', '打野', '游走']
    }
  },
  computed: {
    availableHeroes() {
      const used = [...this.teamPicks, ...this.enemyPicks, ...this.banned]
      return this.heroes.filter(h => !used.includes(h))
    },
    filteredTeamHeroes() {
      return this.filterHeroes(this.teamSearch, this.availableHeroes)
    },
    filteredEnemyHeroes() {
      return this.filterHeroes(this.enemySearch, this.availableHeroes)
    },
    filteredBannedHeroes() {
      return this.filterHeroes(this.bannedSearch, this.availableHeroes)
    }
  },
  methods: {
    filterHeroes(search, heroes) {
      if (!search) return heroes
      const searchLower = search.toLowerCase()
      return heroes.filter(hero => {
        const nameMatch = hero.toLowerCase().includes(searchLower)
        const pinyinMatch = this.matchPinyin(hero, searchLower)
        return nameMatch || pinyinMatch
      })
    },
    matchPinyin(hero, search) {
      // 简单的拼音匹配逻辑
      const pinyinMap = {
        '后羿': 'hy',
        '鲁班七号': 'lbqh',
        '孙尚香': 'ssx',
        '狄仁杰': 'drj',
        '马可波罗': 'mkbl',
        '李元芳': 'lyf',
        '虞姬': 'yj',
        '黄忠': 'hz',
        '成吉思汗': 'cjsh',
        '伽罗': 'jl',
        '公孙离': 'gsl',
        '百里守约': 'blsy',
        '蒙犽': 'mm',
        '艾琳': 'al',
        '戈娅': 'gy',
        '莱西奥': 'lxo',
        '妲己': 'dj',
        '安琪拉': 'aql',
        '小乔': 'xq',
        '王昭君': 'wzj',
        '甄姬': 'zj',
        '貂蝉': 'dc',
        '诸葛亮': 'zgl',
        '高渐离': 'gjl',
        '周瑜': 'zy',
        '扁鹊': 'bq',
        '张良': 'zl',
        '不知火舞': 'bzhw',
        '嬴政': 'yz',
        '武则天': 'wzt',
        '沈梦溪': 'smx',
        '上官婉儿': 'sgwe',
        '嫦娥': 'ce',
        '司马懿': 'smy',
        '弈星': 'yx',
        '米莱狄': 'mld',
        '女娲': 'nw',
        '杨玉环': 'yyh',
        '干将莫邪': 'gjmy',
        '姜子牙': 'jzy',
        '海月': 'hy',
        '西施': 'xs',
        '金蝉': 'jc',
        '元流之子(法师)': 'ylzzfs',
        '海诺': 'hn',
        '亚瑟': 'ys',
        '程咬金': 'cyj',
        '吕布': 'lb',
        '夏侯惇': 'xhd',
        '关羽': 'gy',
        '老夫子': 'lfz',
        '花木兰': 'hml',
        '达摩': 'dm',
        '钟无艳': 'zwy',
        '白起': 'bq',
        '狂铁': 'kt',
        '李信': 'lx',
        '孙策': 'sc',
        '猪八戒': 'zbj',
        '蒙恬': 'mt',
        '夏洛特': 'xlt',
        '姬小满': 'jxm',
        '亚连': 'yl',
        '盘古': 'pg',
        '梦奇': 'mq',
        '哪吒': 'nz',
        '杨戬': 'yj',
        '吕布': 'lb',
        '项羽': 'xy',
        '曹操': 'cc',
        '典韦': 'dw',
        '宫本武藏': 'gbwz',
        '芈月': 'my',
        '赵怀真': 'zhz',
        '司空震': 'skz',
        '马超': 'mc',
        '曜': 'y',
        '橘右京': 'jyj',
        '赵云': 'zy',
        '韩信': 'hx',
        '李白': 'lb',
        '兰陵王': 'llw',
        '阿轲': 'ak',
        '孙悟空': 'swk',
        '铠': 'k',
        '百里玄策': 'blxc',
        '裴擒虎': 'pqh',
        '娜可露露': 'nkll',
        '露娜': 'ln',
        '云中君': 'yzj',
        '镜': 'j',
        '澜': 'l',
        '暃': 'f',
        '云缨': 'yy',
        '影': 'y',
        '苍': 'c',
        '元流之子(刺客)': 'ylzzck',
        '刘备': 'lb',
        '雅典娜': 'ydn',
        '阿古朵': 'agd',
        '庄周': 'zz',
        '刘禅': 'ls',
        '蔡文姬': 'cwj',
        '太乙真人': 'tyzr',
        '大乔': 'dq',
        '鬼谷子': 'ggz',
        '张飞': 'zf',
        '牛魔': 'nm',
        '廉颇': 'lp',
        '盾山': 'ds',
        '明世隐': 'msy',
        '孙膑': 'sb',
        '苏烈': 'sl',
        '东皇太一': 'dhty',
        '瑶': 'y',
        '鲁班大师': 'lbds',
        '桑启': 'sq',
        '朵莉亚': 'dly',
        '少司缘': 'ssy',
        '空空儿': 'kke',
        '大司命': 'dsm',
        '元流之子(辅助)': 'ylzzfz',
        '大禹': 'dy',
        '元流之子(射手)': 'ylzzss',
        '孙权': 'sq',
        '蚩奼': 'cc',
        '钟馗': 'zk',
        '刘邦': 'lb'
      }
      return pinyinMap[hero] === search
    },
    getHeroLane(hero) {
      return this.heroRoles[hero] || ''
    },
    selectTeamHero(hero) {
      this.newTeamHero = hero
      this.teamSearch = hero
      this.showTeamDropdown = false
    },
    selectEnemyHero(hero) {
      this.newEnemyHero = hero
      this.enemySearch = hero
      this.showEnemyDropdown = false
    },
    selectBannedHero(hero) {
      this.newBannedHero = hero
      this.bannedSearch = hero
      this.showBannedDropdown = false
    },
    hideDropdown(type) {
      setTimeout(() => {
        if (type === 'team') this.showTeamDropdown = false
        if (type === 'enemy') this.showEnemyDropdown = false
        if (type === 'banned') this.showBannedDropdown = false
      }, 200)
    },
    addTeamPick() {
      if (this.newTeamHero && !this.teamPicks.includes(this.newTeamHero)) {
        this.teamPicks.push(this.newTeamHero)
        this.newTeamHero = ''
        this.teamSearch = ''
      }
    },
    removeTeamPick(index) {
      this.teamPicks.splice(index, 1)
    },
    addEnemyPick() {
      if (this.newEnemyHero && !this.enemyPicks.includes(this.newEnemyHero)) {
        this.enemyPicks.push(this.newEnemyHero)
        this.newEnemyHero = ''
        this.enemySearch = ''
      }
    },
    removeEnemyPick(index) {
      this.enemyPicks.splice(index, 1)
    },
    addBanned() {
      if (this.newBannedHero && !this.banned.includes(this.newBannedHero)) {
        this.banned.push(this.newBannedHero)
        this.newBannedHero = ''
        this.bannedSearch = ''
      }
    },
    removeBanned(index) {
      this.banned.splice(index, 1)
    },
    analyze() {
      this.$emit('analyze', {
        floor: this.floor,
        position: this.position,
        team_picks: this.teamPicks,
        enemy_picks: this.enemyPicks,
        banned: this.banned
      })
    }
  }
}
</script>

<style scoped>
.input-panel {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 24px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.panel-title {
  font-size: 20px;
  font-weight: 600;
  margin-bottom: 24px;
  color: #00d4ff;
  text-align: center;
  text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
}

.form-group {
  margin-bottom: 20px;
}

.form-label {
  display: block;
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 8px;
}

.form-select {
  width: 100%;
  padding: 10px 12px;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  color: #fff;
  font-size: 14px;
  outline: none;
  transition: all 0.3s;
}

.form-select:focus {
  border-color: #00d4ff;
  box-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
}

.form-input {
  width: 100%;
  padding: 10px 12px;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  color: #fff;
  font-size: 14px;
  outline: none;
  transition: all 0.3s;
}

.form-input:focus {
  border-color: #00d4ff;
  box-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
}

.form-input::placeholder {
  color: rgba(255, 255, 255, 0.4);
}

.position-buttons {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.btn-position {
  padding: 8px 16px;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  color: rgba(255, 255, 255, 0.8);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s;
}

.btn-position:hover {
  border-color: #00d4ff;
  color: #00d4ff;
}

.btn-position.active {
  background: rgba(0, 212, 255, 0.3);
  border-color: #00d4ff;
  color: #00d4ff;
  box-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
}

.hero-input-row {
  display: flex;
  gap: 8px;
  margin-top: 8px;
}

.hero-select-wrapper {
  flex: 1;
  position: relative;
}

.hero-search {
  width: 100%;
  box-sizing: border-box;
}

.hero-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: rgba(0, 0, 0, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  margin-top: 4px;
  max-height: 200px;
  overflow-y: auto;
  z-index: 100;
  backdrop-filter: blur(10px);
}

.hero-dropdown-item {
  padding: 10px 12px;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: background 0.2s;
  color: #fff;
}

.hero-dropdown-item:hover {
  background: rgba(0, 212, 255, 0.2);
}

.hero-lane {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.5);
  background: rgba(255, 255, 255, 0.1);
  padding: 2px 8px;
  border-radius: 10px;
}

.hero-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  min-height: 32px;
}

.tag {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 16px;
  font-size: 13px;
  animation: fadeIn 0.3s ease;
}

.tag-team {
  background: rgba(0, 212, 255, 0.2);
  border: 1px solid rgba(0, 212, 255, 0.5);
  color: #00d4ff;
}

.tag-enemy {
  background: rgba(255, 68, 68, 0.2);
  border: 1px solid rgba(255, 68, 68, 0.5);
  color: #ff4444;
}

.tag-banned {
  background: rgba(255, 165, 0, 0.2);
  border: 1px solid rgba(255, 165, 0, 0.5);
  color: #ffa500;
}

.tag-remove {
  background: none;
  border: none;
  color: inherit;
  cursor: pointer;
  font-size: 16px;
  padding: 0 2px;
  opacity: 0.7;
  transition: opacity 0.2s;
}

.tag-remove:hover {
  opacity: 1;
}

.btn {
  padding: 10px 16px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s;
}

.btn-add {
  background: rgba(0, 212, 255, 0.3);
  border: 1px solid rgba(0, 212, 255, 0.5);
  color: #00d4ff;
}

.btn-add:hover:not(:disabled) {
  background: rgba(0, 212, 255, 0.5);
  box-shadow: 0 0 15px rgba(0, 212, 255, 0.3);
}

.btn-analyze {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #00d4ff, #7b2ff7);
  color: #fff;
  font-size: 16px;
  font-weight: 600;
  margin-top: 24px;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);
}

.btn-analyze:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0, 212, 255, 0.4);
}

.btn-analyze:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@keyframes fadeIn {
  from { opacity: 0; transform: scale(0.9); }
  to { opacity: 1; transform: scale(1); }
}
</style>
