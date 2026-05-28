<template>
  <div id="app" class="app-container">
    <header class="app-header">
      <h1 class="app-title">
        <span class="gradient-text">王者荣耀智能BP系统</span>
      </h1>
      <p class="app-subtitle">多Agent架构 · 智能推荐</p>
    </header>

    <main class="app-main">
      <div class="content-grid">
        <div class="left-panel">
          <InputPanel
            :heroes="heroes"
            :analyzing="analyzing"
            @analyze="handleAnalyze"
          />
          <StatusPanel :status="agentStatus" />
        </div>

        <div class="right-panel">
          <ResultPanel :recommendations="recommendations" />
        </div>
      </div>
    </main>

    <footer class="app-footer">
      <button @click="initializeData" class="btn btn-init" :disabled="initializing">
        {{ initializing ? '初始化中...' : '初始化数据' }}
      </button>
    </footer>
  </div>
</template>

<script>
import InputPanel from './components/InputPanel.vue'
import ResultPanel from './components/ResultPanel.vue'
import StatusPanel from './components/StatusPanel.vue'

export default {
  name: 'App',
  components: {
    InputPanel,
    ResultPanel,
    StatusPanel
  },
  data() {
    return {
      heroes: [],
      recommendations: [],
      agentStatus: {
        data_collection: 'pending',
        data_analysis: 'pending',
        bp_strategy: 'pending'
      },
      initializing: false,
      analyzing: false
    }
  },
  mounted() {
    this.loadHeroes()
  },
  methods: {
    async loadHeroes() {
      try {
        const response = await fetch('http://localhost:8000/api/heroes')
        const data = await response.json()
        this.heroes = data.heroes.map(h => h.name)
      } catch (error) {
        console.error('加载英雄列表失败:', error)
      }
    },
    async initializeData() {
      this.initializing = true
      this.agentStatus = {
        data_collection: 'running',
        data_analysis: 'pending',
        bp_strategy: 'pending'
      }

      try {
        const response = await fetch('http://localhost:8000/api/initialize', {
          method: 'POST'
        })
        const data = await response.json()

        if (data.status === 'success') {
          this.agentStatus = {
            data_collection: 'completed',
            data_analysis: 'completed',
            bp_strategy: 'pending'
          }
          await this.loadHeroes()
        } else {
          this.agentStatus.data_collection = 'failed'
        }
      } catch (error) {
        console.error('初始化失败:', error)
        this.agentStatus.data_collection = 'failed'
      } finally {
        this.initializing = false
      }
    },
    async handleAnalyze(params) {
      this.analyzing = true
      this.agentStatus.bp_strategy = 'running'

      try {
        const response = await fetch('http://localhost:8000/api/analyze', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(params)
        })
        const data = await response.json()

        if (data.status === 'success') {
          this.recommendations = data.data.recommendations
          this.agentStatus.bp_strategy = 'completed'
        } else {
          this.agentStatus.bp_strategy = 'failed'
        }
      } catch (error) {
        console.error('分析失败:', error)
        this.agentStatus.bp_strategy = 'failed'
      } finally {
        this.analyzing = false
      }
    }
  }
}
</script>

<style>
@import './styles/theme.css';

.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  padding: 20px;
  position: relative;
  z-index: 1;
}

.app-header {
  text-align: center;
  padding: 30px 0;
}

.app-title {
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 8px;
  text-shadow: 0 0 30px var(--glow-primary);
}

.app-subtitle {
  font-size: 16px;
  color: var(--text-muted);
  letter-spacing: 4px;
}

.app-main {
  flex: 1;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
}

.content-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.left-panel {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.right-panel {
  display: flex;
  flex-direction: column;
}

.app-footer {
  text-align: center;
  padding: 30px 0;
}

.btn-init {
  padding: 12px 32px;
  background: linear-gradient(135deg, var(--secondary-color), #5a1fd6);
  color: #fff;
  font-size: 14px;
  font-weight: 500;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-init:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px var(--glow-secondary);
}

.btn-init:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@media (max-width: 1024px) {
  .content-grid {
    grid-template-columns: 1fr;
  }

  .app-title {
    font-size: 28px;
  }
}
</style>
