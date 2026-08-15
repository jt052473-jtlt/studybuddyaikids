import { insightEngine } from '../core/insightEngine.js';
import { profileManager, escapeHtml } from '../core/profileManager.js';

export function renderParentDashboard() {
  const profile = profileManager.loadProfile();
  if (!profile) return;

  const strengths = insightEngine.calculateStrengths(profile);
  const weaknesses = insightEngine.calculateWeaknesses(profile);
  const suggestions = insightEngine.generateSuggestions(profile);
  const breakdown = insightEngine.buildSubjectBreakdown(profile);
  const readiness = insightEngine.calculateGMASReadiness(profile);

  const summary = document.getElementById('dashboard-summary');
  if (summary) {
    summary.innerHTML = `
      <h3>Child Profile: ${escapeHtml(profile.username)}</h3>
      <p>Grade Band: ${escapeHtml(profile.gradeBand || 'K-5')}</p>
      <p>⭐ Total Stars: ${profile.stars || 0}</p>
      <p>🏆 Badges Earned: ${(profile.badges || []).length}</p>
    `;
  }

  const strList = document.getElementById('strengths-list');
  if (strList) {
    strList.innerHTML = strengths.length
      ? strengths.map((s) => `<p>✨ <strong>${escapeHtml(s.subject.toUpperCase())}</strong> — ${Math.round(s.accuracy * 100)}% Accuracy</p>`).join('')
      : '<p>Keep practicing to highlight strengths here!</p>';
  }

  const weakList = document.getElementById('needs-work-list');
  if (weakList) {
    weakList.innerHTML = weaknesses.length
      ? weaknesses.map((w) => `<p>💡 <strong>${escapeHtml(w.subject.toUpperCase())}</strong> — ${escapeHtml(w.reason)}</p>`).join('')
      : '<p>Great effort! Nothing needs extra work right now.</p>';
  }

  const suggestionsEl = document.getElementById('suggestions-list');
  if (suggestionsEl) {
    suggestionsEl.innerHTML = suggestions
      .map((s) => `
        <div class="suggestion-item" style="display: flex; justify-content: space-between; align-items: center; padding: 8px 0; border-bottom: 1px solid #eee;">
          <p style="margin: 0;">${escapeHtml(s.text)}</p>
          ${s.action ? `<button class="action-button small" data-action="${escapeHtml(s.action)}" data-subject="${escapeHtml(s.subject || '')}" data-grade="${escapeHtml(s.grade || '')}">Practice →</button>` : ''}
        </div>
      `)
      .join('');
    
    suggestionsEl.onclick = (e) => {
      const btn = e.target.closest('button[data-action]');
      if (!btn) return;
      window.dispatchEvent(new CustomEvent('startSuggestedPractice', {
        detail: { subject: btn.dataset.subject, grade: btn.dataset.grade },
      }));
    };
  }

  const table = document.getElementById('subject-breakdown-table');
  if (table) {
    table.innerHTML = breakdown.length
      ? breakdown.map((b) => `
          <div class="subject-row" style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; padding: 8px 0; border-bottom: 1px solid #eee; font-size: 14px;">
            <span><strong>${escapeHtml(b.subject.toUpperCase())}</strong></span>
            <span>${Math.round(b.accuracy * 100)}%</span>
            <span>⭐ ${b.stars}</span>
            <span>🏆 ${b.badges}</span>
            <span>⏱️ ${b.timeSpent}m</span>
          </div>
        `).join('')
      : '<p>No subject stats recorded yet.</p>';
  }

  const readEl = document.getElementById('gmas-readiness');
  if (readEl) {
    readEl.innerHTML = `<p style="font-weight: 700; font-size: 18px; color: ${readiness === 'Ready' ? '#10B981' : '#F59E0B'};">${escapeHtml(readiness)}</p>`;
  }

  const actList = document.getElementById('weekly-activity-list');
  if (actList) {
    actList.innerHTML = renderWeeklyActivity(profile);
  }

  const galleryEl = document.getElementById('gallery-preview');
  if (galleryEl) {
    galleryEl.innerHTML = (profile.gallery || []).length
      ? profile.gallery.slice(-6).map((item) => `
          <div class="gallery-item" style="display: inline-block; margin: 4px; text-align: center;">
            <img src="${item.dataURL}" class="gallery-thumb" alt="${escapeHtml(item.title)}" style="width: 70px; height: 70px; object-fit: cover; border-radius: 8px;" />
            <p class="gallery-title" style="font-size: 10px; margin: 2px 0;">${escapeHtml(item.title)}</p>
          </div>
        `).join('')
      : '<p>No artwork saved yet.</p>';
  }
}

function renderWeeklyActivity(profile) {
  const days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'];
  const labels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const activity = profile.weeklyActivity || {};
  const max = Math.max(...days.map((d) => activity[d] || 0), 1);

  return days
    .map((day, i) => {
      const count = activity[day] || 0;
      const heightPct = Math.round((count / max) * 100);
      return `
        <div class="activity-bar-wrap" style="display: flex; flex-direction: column; align-items: center; flex: 1; gap: 4px;">
          <div class="activity-bar" style="height:${Math.max(heightPct, 10)}%; width: 100%; max-width: 24px; background: #6C63FF; border-radius: 4px;" title="${count} questions"></div>
          <span class="activity-day-label" style="font-size: 10px; text-transform: uppercase;">${labels[i]}</span>
        </div>
      `;
    })
    .join('');
}
