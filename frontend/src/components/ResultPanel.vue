<template>
  <div class="result-panel">
    <h2 class="panel-title">推荐结果</h2>

    <div v-if="!recommendations.length" class="empty-state">
      <div class="empty-icon">🎯</div>
      <p>输入BP信息后点击"开始分析"</p>
    </div>

    <div v-else class="recommendations">
      <div v-for="(rec, index) in recommendations" :key="index" class="rec-card" :style="{ animationDelay: index * 0.1 + 's' }">
        <div class="rec-header">
          <span class="rec-rank">TOP {{ index + 1 }}</span>
          <span class="rec-tier" :class="'tier-' + rec.tier.toLowerCase()">{{ rec.tier }}</span>
        </div>

        <div class="rec-hero">{{ rec.hero }}</div>

        <div class="rec-score">
          <div class="score-bar">
            <div class="score-fill" :style="{ width: rec.score + '%' }"></div>
          </div>
          <span class="score-value">{{ rec.score }}分</span>
        </div>

        <div class="rec-reasons">
          <div v-for="(reason, i) in rec.reasons" :key="i" class="reason-item">
            <span class="reason-icon">✓</span>
            <span>{{ reason }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultPanel',
  props: {
    recommendations: {
      type: Array,
      default: () => []
    }
  }
}
</script>

<style scoped>
.result-panel {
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

.empty-state {
  text-align: center;
  padding: 40px 20px;
  color: rgba(255, 255, 255, 0.5);
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.recommendations {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.rec-card {
  background: rgba(0, 0, 0, 0.3);
  border-radius: 12px;
  padding: 16px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  animation: slideIn 0.5s ease forwards;
  opacity: 0;
  transform: translateY(20px);
}

.rec-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.rec-rank {
  font-size: 14px;
  font-weight: 600;
  color: #7b2ff7;
  text-shadow: 0 0 10px rgba(123, 47, 247, 0.5);
}

.rec-tier {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
}

.tier-t0 {
  background: linear-gradient(135deg, #ffd700, #ff8c00);
  color: #000;
}

.tier-t1 {
  background: linear-gradient(135deg, #00d4ff, #0088cc);
  color: #fff;
}

.tier-t2 {
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
}

.tier-t3 {
  background: rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.7);
}

.rec-hero {
  font-size: 24px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 12px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
}

.rec-score {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.score-bar {
  flex: 1;
  height: 8px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
  overflow: hidden;
}

.score-fill {
  height: 100%;
  background: linear-gradient(90deg, #00d4ff, #7b2ff7);
  border-radius: 4px;
  transition: width 1s ease;
}

.score-value {
  font-size: 14px;
  font-weight: 600;
  color: #00d4ff;
  min-width: 50px;
  text-align: right;
}

.rec-reasons {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.reason-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: rgba(255, 255, 255, 0.8);
}

.reason-icon {
  color: #00ff88;
  font-weight: bold;
}

@keyframes slideIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
