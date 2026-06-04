/**
 * happili PWA – Application Logic
 * Handles: navigation, check-in, review, stats, history, voice input, PWA install
 */
(function() {
'use strict';

// ═══════════════════════════════════════════════════
// STATE
// ═══════════════════════════════════════════════════
const state = {
  currentPage: 'home',
  scores: { checkin: { happiness: null, energy: null, stress: null },
            review: { happiness: null, energy: null, stress: null } },
  deferredPrompt: null,
  isOnline: navigator.onLine,
};

// ═══════════════════════════════════════════════════
// INIT
// ═══════════════════════════════════════════════════
function init() {
  registerSW();
  setGreeting();
  setTodayDate();
  buildAllScales();
  loadQuickStats();
  setupOnlineListener();

  // Hide splash after load
  setTimeout(() => {
    document.getElementById('splash').classList.add('hidden');
  }, 1200);

  // Listen for PWA install prompt
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    state.deferredPrompt = e;
    document.getElementById('installBtn').style.display = 'block';
  });

  // Show install hint on mobile
  if (isMobile() && !isStandalone()) {
    setTimeout(() => showToast('📲 Zum Home-Bildschirm hinzufügen für App-Feeling'), 3000);
  }
}

// ═══════════════════════════════════════════════════
// SERVICE WORKER
// ═══════════════════════════════════════════════════
function registerSW() {
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/static/sw.js')
      .then(() => console.log('🟢 SW registered'))
      .catch(() => console.log('🔴 SW failed'));
  }
}

// ═══════════════════════════════════════════════════
// NAVIGATION
// ═══════════════════════════════════════════════════
function navigateTo(pageName) {
  // Deactivate all pages
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  // Activate target
  const target = document.getElementById('page-' + pageName);
  if (target) target.classList.add('active');
  state.currentPage = pageName;

  // Update tab bar
  document.querySelectorAll('.tab-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.page === pageName);
  });

  // Load data for specific pages
  if (pageName === 'stats') loadStats();
  if (pageName === 'history') loadHistory();

  // Scroll to top
  document.getElementById('appMain').scrollTop = 0;
}

function openCheckin() {
  resetForm('checkin');
  navigateTo('checkin');
}

function openReview() {
  resetForm('review');
  navigateTo('review');
}

function resetForm(type) {
  state.scores[type] = { happiness: null, energy: null, stress: null };
  document.querySelectorAll(`#page-${type} .scale-btn`).forEach(b => b.classList.remove('selected'));
  const textareas = document.querySelectorAll(`#page-${type} textarea`);
  textareas.forEach(t => t.value = '');
  document.getElementById(type + 'Result').textContent = '';
  document.getElementById(type + 'Result').className = 'form-result';
}

// ═══════════════════════════════════════════════════
// SCALE BUILDERS
// ═══════════════════════════════════════════════════
function buildAllScales() {
  buildScale('checkinHappinessScale', 'checkin', 'happiness');
  buildScale('checkinEnergyScale', 'checkin', 'energy');
  buildScale('checkinStressScale', 'checkin', 'stress');
  buildScale('reviewHappinessScale', 'review', 'happiness');
  buildScale('reviewEnergyScale', 'review', 'energy');
  buildScale('reviewStressScale', 'review', 'stress');
}

function buildScale(containerId, formType, scoreKey) {
  const container = document.getElementById(containerId);
  if (!container) return;
  container.innerHTML = '';
  for (let i = 1; i <= 10; i++) {
    const btn = document.createElement('button');
    btn.className = 'scale-btn';
    btn.textContent = i;
    btn.addEventListener('click', () => selectScore(containerId, formType, scoreKey, i));
    container.appendChild(btn);
  }
}

function selectScore(containerId, formType, scoreKey, value) {
  state.scores[formType][scoreKey] = value;
  const container = document.getElementById(containerId);
  container.querySelectorAll('.scale-btn').forEach(b => b.classList.remove('selected'));
  event.target.classList.add('selected');
}

// ═══════════════════════════════════════════════════
// SAVE ENTRIES
// ═══════════════════════════════════════════════════
async function saveCheckin() {
  return save('checkin');
}

async function saveReview() {
  return save('review');
}

async function save(type) {
  const scores = state.scores[type];
  if (!scores.happiness) {
    showToast('Bitte wähle deine Happiness-Skala 🙃');
    return;
  }

  const resultEl = document.getElementById(type + 'Result');
  resultEl.textContent = '⏳ Speichere...';
  resultEl.className = 'form-result';

  const data = {
    type: type,
    happiness: scores.happiness,
    energy: scores.energy,
    stress: scores.stress,
    notes: getVal(type + 'Notes'),
  };

  if (type === 'review') {
    data.gratitude = getVal('reviewGratitude');
    data.win = getVal('reviewWin');
  }

  try {
    const resp = await fetch('/api/entry', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    const json = await resp.json();

    if (json.status === 'ok') {
      resultEl.textContent = '✅ ' + json.message;
      resultEl.className = 'form-result success';

      // Navigate home after 1.5s
      setTimeout(() => navigateTo('home'), 1500);
      loadQuickStats();
    } else {
      resultEl.textContent = '❌ ' + (json.error || 'Fehler');
      resultEl.className = 'form-result error';
    }
  } catch (e) {
    resultEl.textContent = '📡 Keine Verbindung';
    resultEl.className = 'form-result error';
  }
}

function getVal(id) {
  const el = document.getElementById(id);
  return el ? el.value.trim() || null : null;
}

// ═══════════════════════════════════════════════════
// QUICK STATS
// ═══════════════════════════════════════════════════
async function loadQuickStats() {
  try {
    const resp = await fetch('/api/stats?days=7');
    const data = await resp.json();

    if (data.avg_happiness !== null) {
      document.getElementById('quickStatsRow').style.display = 'flex';
      document.getElementById('miniHappiness').textContent = data.avg_happiness;
      document.getElementById('miniEnergy').textContent = data.avg_energy || '–';
      document.getElementById('miniStress').textContent = data.avg_stress || '–';

      // Buddy message based on happiness
      const buddyMsg = document.getElementById('buddyMessage');
      if (data.avg_happiness >= 8) {
        buddyMsg.textContent = 'Starke Woche! Deine Happiness ist im grünen Bereich. Bleib dran! 🙃';
      } else if (data.avg_happiness >= 6) {
        buddyMsg.textContent = 'Solide. Ein paar kleine Anpassungen, und du bist wieder oben. Was brauchst du?';
      } else {
        buddyMsg.textContent = 'Diese Woche war herausfordernd, oder? Lass uns schauen, was dir helfen kann.';
      }
    }
  } catch (e) { /* silently fail */ }
}

// ═══════════════════════════════════════════════════
// STATS PAGE
// ═══════════════════════════════════════════════════
async function loadStats() {
  const days = document.getElementById('statsDays').value;
  try {
    const resp = await fetch('/api/stats?days=' + days);
    const data = await resp.json();

    document.getElementById('statAvgHappy').textContent = data.avg_happiness || '–';
    document.getElementById('statAvgEnergy').textContent = data.avg_energy || '–';
    document.getElementById('statAvgStress').textContent = data.avg_stress || '–';
    document.getElementById('statTotal').textContent = data.total_entries;

    // Build bar chart
    const chart = document.getElementById('happinessChart');
    chart.innerHTML = '';
    const trend = data.happiness_trend || [];
    trend.forEach(d => {
      const div = document.createElement('div');
      div.className = 'bar-item';
      div.innerHTML = `
        <div class="bar-fill" style="height:${(d.value / 10) * 100}px"></div>
        <span class="bar-label">${d.value}</span>
      `;
      chart.appendChild(div);
    });
    if (trend.length === 0) {
      chart.innerHTML = '<p style="color:var(--muted);font-size:13px">Noch keine Daten.</p>';
    }
  } catch (e) {
    showToast('Stats konnten nicht geladen werden');
  }
}

// ═══════════════════════════════════════════════════
// HISTORY PAGE
// ═══════════════════════════════════════════════════
async function loadHistory() {
  const filter = document.getElementById('historyFilter').value;
  const list = document.getElementById('historyList');
  list.innerHTML = '<p style="color:var(--muted);font-size:13px">Lade...</p>';

  try {
    let url = '/api/entries?limit=50';
    if (filter) url += '&type=' + filter;

    const resp = await fetch(url);
    const data = await resp.json();

    if (data.entries.length === 0) {
      list.innerHTML = '<p style="color:var(--muted);font-size:13px;text-align:center;padding:20px">Noch keine Einträge.</p>';
      return;
    }

    list.innerHTML = data.entries.map(e => `
      <div class="history-entry">
        <div class="he-top">
          <span class="he-type ${e.type}">${e.type === 'checkin' ? '☀️ Check-in' : '🌙 Review'}</span>
          <span class="he-date">${formatDate(e.date)}</span>
        </div>
        <div class="he-scores">
          ${e.happiness ? '<span>😊 ' + e.happiness + '</span>' : ''}
          ${e.energy ? '<span>⚡ ' + e.energy + '</span>' : ''}
          ${e.stress ? '<span>😰 ' + e.stress + '</span>' : ''}
        </div>
        ${e.notes ? '<div class="he-note">' + escapeHtml(e.notes.substring(0, 100)) + '</div>' : ''}
        ${e.win ? '<div class="he-note" style="color:var(--good)">✨ ' + escapeHtml(e.win.substring(0, 80)) + '</div>' : ''}
      </div>
    `).join('');
  } catch (e) {
    list.innerHTML = '<p style="color:var(--bad)">Fehler beim Laden.</p>';
  }
}

// ═══════════════════════════════════════════════════
// VOICE INPUT
// ═══════════════════════════════════════════════════
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;
let voiceTargetId = null;

function startVoice(targetId) {
  voiceTargetId = targetId;

  if (!SpeechRecognition) {
    showToast('Spracheingabe nicht unterstützt 🎤');
    return;
  }

  recognition = new SpeechRecognition();
  recognition.lang = 'de-DE';
  recognition.interimResults = false;
  recognition.continuous = false;

  recognition.onstart = () => {
    document.getElementById('voiceOverlay').style.display = 'flex';
  };

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    const el = document.getElementById(voiceTargetId);
    if (el) {
      el.value = (el.value + ' ' + transcript).trim();
    }
    stopVoice();
  };

  recognition.onerror = (e) => {
    showToast('Sprachfehler: ' + e.error);
    stopVoice();
  };

  recognition.onend = () => stopVoice();

  recognition.start();
}

function stopVoice() {
  document.getElementById('voiceOverlay').style.display = 'none';
  if (recognition) {
    try { recognition.stop(); } catch (e) {}
    recognition = null;
  }
  voiceTargetId = null;
}

// ═══════════════════════════════════════════════════
// PWA INSTALL
// ═══════════════════════════════════════════════════
function installPWA() {
  if (state.deferredPrompt) {
    state.deferredPrompt.prompt();
    state.deferredPrompt.userChoice.then(() => {
      state.deferredPrompt = null;
      document.getElementById('installBtn').style.display = 'none';
    });
  }
}

// ═══════════════════════════════════════════════════
// HELPERS
// ═══════════════════════════════════════════════════
function setGreeting() {
  const hour = new Date().getHours();
  let greeting, emoji;
  if (hour < 12) { greeting = 'Guten Morgen, Anna!'; emoji = '☀️'; }
  else if (hour < 18) { greeting = 'Guten Tag, Anna!'; emoji = '🌤️'; }
  else { greeting = 'Guten Abend, Anna!'; emoji = '🌙'; }
  document.getElementById('greeting').textContent = greeting;
  document.getElementById('greetingEmoji').textContent = emoji;
}

function setTodayDate() {
  const now = new Date();
  const days = ['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
  const months = ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
  document.getElementById('todayDate').textContent =
    days[now.getDay()] + ', ' + now.getDate() + '. ' + months[now.getMonth()] + ' ' + now.getFullYear();
}

function formatDate(dateStr) {
  if (!dateStr) return '';
  const d = new Date(dateStr);
  return d.getDate() + '.' + (d.getMonth() + 1) + '.' + d.getFullYear();
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function isMobile() {
  return /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
}

function isStandalone() {
  return window.matchMedia('(display-mode: standalone)').matches ||
         navigator.standalone ||
         document.referrer.includes('android-app://');
}

function showToast(msg) {
  const toast = document.getElementById('toast');
  toast.textContent = msg;
  toast.classList.add('show');
  clearTimeout(toast._timeout);
  toast._timeout = setTimeout(() => toast.classList.remove('show'), 2500);
}

function setupOnlineListener() {
  window.addEventListener('online', () => {
    state.isOnline = true;
    showToast('✅ Wieder online');
    loadQuickStats();
  });
  window.addEventListener('offline', () => {
    state.isOnline = false;
    showToast('📡 Du bist offline');
  });
}

// ═══════════════════════════════════════════════════
// EXPORT TO WINDOW
// ═══════════════════════════════════════════════════
window.navigateTo = navigateTo;
window.openCheckin = openCheckin;
window.openReview = openReview;
window.saveCheckin = saveCheckin;
window.saveReview = saveReview;
window.loadStats = loadStats;
window.loadHistory = loadHistory;
window.startVoice = startVoice;
window.stopVoice = stopVoice;
window.installPWA = installPWA;

// ═══════════════════════════════════════════════════
// START
// ═══════════════════════════════════════════════════
document.addEventListener('DOMContentLoaded', init);

})();
