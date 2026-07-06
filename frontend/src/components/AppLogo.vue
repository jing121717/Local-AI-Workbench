<template>
  <svg viewBox="0 0 200 200" class="logo-svg">
    <defs>
      <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
        <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
      </linearGradient>
      
      <linearGradient id="brainGrad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#fff;stop-opacity:1" />
        <stop offset="100%" style="stop-color:#e0e7ff;stop-opacity:1" />
      </linearGradient>
      
      <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#667eea" flood-opacity="0.3"/>
      </filter>
    </defs>
    
    <circle cx="100" cy="100" r="95" fill="url(#bgGrad)" filter="url(#shadow)"/>
    
    <circle cx="100" cy="100" r="85" fill="none" stroke="rgba(255,255,255,0.2)"/>
    
    <path d="M60 100 Q70 60 100 60 Q130 60 140 100 Q130 140 100 140 Q70 140 60 100" fill="url(#brainGrad)" opacity="0.9"/>
    
    <path d="M75 95 Q80 80 100 80 Q120 80 125 95" stroke="#667eea" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M80 105 Q85 120 100 120 Q115 120 120 105" stroke="#667eea" stroke-width="3" fill="none" stroke-linecap="round"/>
    
    <circle cx="85" cy="90" r="5" fill="#764ba2"/>
    <circle cx="115" cy="90" r="5" fill="#764ba2"/>
    
    <circle cx="70" cy="80" r="4" fill="#a78bfa"/>
    <circle cx="130" cy="80" r="4" fill="#a78bfa"/>
    <circle cx="75" cy="120" r="3" fill="#c4b5fd"/>
    <circle cx="125" cy="120" r="3" fill="#c4b5fd"/>
    
    <text x="100" y="170" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="16" font-weight="bold">
      AI工作台
    </text>
  </svg>
</template>

<script setup lang="ts">
</script>

<style scoped>
.logo-svg {
  width: 100%;
  height: 100%;
  animation: logoFloat 4s ease-in-out infinite;
}

@keyframes logoFloat {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  25% { transform: translateY(-5px) rotate(2deg); }
  75% { transform: translateY(5px) rotate(-2deg); }
}
</style>
