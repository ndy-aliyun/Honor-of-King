<template>
  <div class="input-panel">
    <h2 class="panel-title">BP信息输入</h2>

    <div class="form-group">
      <label class="form-label">楼层位置</label>
      <select v-model="floor" class="form-select">
        <option v-for="n in 10" :key="n" :value="n">{{ n }}楼</option>
      </select>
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
        <select v-model="newTeamHero" class="form-select hero-select">
          <option value="">选择英雄</option>
          <option v-for="hero in availableHeroes" :key="hero" :value="hero">{{ hero }}</option>
        </select>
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
        <select v-model="newEnemyHero" class="form-select hero-select">
          <option value="">选择英雄</option>
          <option v-for="hero in availableHeroes" :key="hero" :value="hero">{{ hero }}</option>
        </select>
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
        <select v-model="newBannedHero" class="form-select hero-select">
          <option value="">选择英雄</option>
          <option v-for="hero in availableHeroes" :key="hero" :value="hero">{{ hero }}</option>
        </select>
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
    analyzing: {
      type: Boolean,
      default: false
    }
  },
  data() {
    return {
      floor: 3,
      teamPicks: [],
      enemyPicks: [],
      banned: [],
      newTeamHero: '',
      newEnemyHero: '',
      newBannedHero: ''
    }
  },
  computed: {
    availableHeroes() {
      const used = [...this.teamPicks, ...this.enemyPicks, ...this.banned]
      return this.heroes.filter(h => !used.includes(h))
    }
  },
  methods: {
    addTeamPick() {
      if (this.newTeamHero && !this.teamPicks.includes(this.newTeamHero)) {
        this.teamPicks.push(this.newTeamHero)
        this.newTeamHero = ''
      }
    },
    removeTeamPick(index) {
      this.teamPicks.splice(index, 1)
    },
    addEnemyPick() {
      if (this.newEnemyHero && !this.enemyPicks.includes(this.newEnemyHero)) {
        this.enemyPicks.push(this.newEnemyHero)
        this.newEnemyHero = ''
      }
    },
    removeEnemyPick(index) {
      this.enemyPicks.splice(index, 1)
    },
    addBanned() {
      if (this.newBannedHero && !this.banned.includes(this.newBannedHero)) {
        this.banned.push(this.newBannedHero)
        this.newBannedHero = ''
      }
    },
    removeBanned(index) {
      this.banned.splice(index, 1)
    },
    analyze() {
      this.$emit('analyze', {
        floor: this.floor,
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

.hero-input-row {
  display: flex;
  gap: 8px;
  margin-top: 8px;
}

.hero-select {
  flex: 1;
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
