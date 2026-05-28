<template>
  <div class="status-panel">
    <h3 class="status-title">Agent执行状态</h3>

    <div class="status-list">
      <div v-for="(item, index) in statusItems" :key="index" class="status-item">
        <div class="status-icon" :class="item.status">
          <span v-if="item.status === 'completed'">✓</span>
          <span v-else-if="item.status === 'running'" class="loading-spinner"></span>
          <span v-else-if="item.status === 'failed'">✗</span>
          <span v-else>○</span>
        </div>
        <div class="status-info">
          <div class="status-name">{{ item.name }}</div>
          <div class="status-text">{{ getStatusText(item.status) }}</div>
        </div>
      </div>
    </div>

    <div v-if="showProgress" class="progress-bar">
      <div class="progress-fill" :style="{ width: progress + '%' }"></div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StatusPanel',
  props: {
    status: {
      type: Object,
      default: () => ({
        data_collection: 'pending',
        data_analysis: 'pending',
        bp_strategy: 'pending'
      })
    }
  },
  computed: {
    statusItems() {
      return [
        { name: '数据采集', status: this.status.data_collection || 'pending' },
        { name: '数据分析', status: this.status.data_analysis || 'pending' },
        { name: 'BP策略生成', status: this.status.bp_strategy || 'pending' }
      ]
    },
    showProgress() {
      return Object.values(this.status).some(s => s === 'running')
    },
    progress() {
      const statuses = Object.values(this.status)
      const completed = statuses.filter(s => s === 'completed').length
      return (completed / statuses.length) * 100
    }
  },
  methods: {
    getStatusText(status) {
      const texts = {
        pending: '等待中',
        running: '执行中...',
        completed: '已完成',
        failed: '失败'
      }
      return texts[status] || status
    }
  }
}
</script>

<style scoped>
.status-panel {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.status-title {
  font-size: 16px;
  font-weight: 600;
  color: #00d4ff;
  margin-bottom: 16px;
  text-align: center;
  text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
}

.status-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.status-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 8px;
}

.status-icon {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: bold;
}

.status-icon.pending {
  background: rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.5);
}

.status-icon.running {
  background: rgba(0, 212, 255, 0.3);
  color: #00d4ff;
  animation: pulse 1.5s infinite;
}

.status-icon.completed {
  background: rgba(0, 255, 136, 0.3);
  color: #00ff88;
}

.status-icon.failed {
  background: rgba(255, 68, 68, 0.3);
  color: #ff4444;
}

.status-info {
  flex: 1;
}

.status-name {
  font-size: 14px;
  font-weight: 500;
  color: #fff;
}

.status-text {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.6);
  margin-top: 2px;
}

.loading-spinner {
  display: inline-block;
  width: 14px;
  height: 14px;
  border: 2px solid rgba(0, 212, 255, 0.3);
  border-top-color: #00d4ff;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

.progress-bar {
  height: 4px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 2px;
  margin-top: 16px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #00d4ff, #7b2ff7);
  border-radius: 2px;
  transition: width 0.5s ease;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.6; }
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>
