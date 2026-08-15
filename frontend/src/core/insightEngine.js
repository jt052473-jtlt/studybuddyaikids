import { escapeHtml } from './profileManager.js';

const GMAS_SUBJECTS = ['math', 'reading', 'science', 'social_studies'];

function accuracyOf(stats) {
  return stats.total > 0 ? stats.correct / stats.total : 0;
}
function hintRateOf(stats) {
  return stats.total > 0 ? stats.hints / stats.total : 0;
}
function skipRateOf(stats) {
  return stats.total > 0 ? stats.skips / stats.total : 0;
}
function avgResponseSecOf(stats) {
  const answered = stats.total - stats.skips;
  return answered > 0 ? stats.totalResponseTimeMs / answered / 1000 : 0;
}

export const insightEngine = {
  calculateStrengths(profile) {
    const strengths = [];
    const stats = profile.subjectStats || {};
    for (const [subject, data] of Object.entries(stats)) {
      const accuracy = accuracyOf(data);
      if (accuracy >= 0.7 && hintRateOf(data) <= 0.2 && avgResponseSecOf(data) <= 6 && data.total >= 3) {
        strengths.push({ subject, accuracy });
      }
    }
    return strengths;
  },

  calculateWeaknesses(profile) {
    const weaknesses = [];
    const stats = profile.subjectStats || {};
    for (const [subject, data] of Object.entries(stats)) {
      const accuracy = accuracyOf(data);
      if (data.total >= 3 && (accuracy <= 0.5 || hintRateOf(data) >= 0.4 || avgResponseSecOf(data) >= 10)) {
        weaknesses.push({ subject, reason: 'accuracy', accuracy });
      }
      if (data.lastPracticed) {
        const daysSince = Math.floor((Date.now() - data.lastPracticed) / 86400000);
        if (daysSince > 7) {
          weaknesses.push({ subject, reason: `Not practiced in ${daysSince} days`, accuracy });
        }
      }
    }
    return weaknesses;
  },

  generateSuggestions(profile) {
    const suggestions = [];
    const weaknesses = this.calculateWeaknesses(profile);

    weaknesses.forEach((w) => {
      suggestions.push({
        text: `Practice ${w.subject} — accuracy is ${Math.round(w.accuracy * 100)}%`,
        action: 'practice',
        subject: w.subject,
        grade: profile.gradeBand,
      });
    });

    const readiness = this.calculateGMASReadiness(profile);
    if (readiness === 'Needs Practice') {
      suggestions.push({
        text: 'Practice GMAS subjects — start with easier questions.',
        action: 'practice',
        subject: 'math',
        grade: profile.gradeBand,
      });
    } else if (readiness === 'Almost Ready') {
      suggestions.push({
        text: 'Almost GMAS ready — try mixed practice across subjects.',
        action: 'practice',
        subject: 'reading',
        grade: profile.gradeBand,
      });
    }

    const last = profile.lastActivityDate;
    if (last) {
      const days = Math.floor((Date.now() - last) / 86400000);
      if (days > 2) {
        suggestions.push({
          text: `Hasn't practiced in ${days} days — let's get back to it.`,
          action: 'practice',
          subject: profile.lastSubject || 'math',
          grade: profile.gradeBand,
        });
      }
    }

    return suggestions.length ? suggestions : [{ text: 'Keep up the great work!', action: null }];
  },

  calculateGMASReadiness(profile) {
    const stats = profile.subjectStats || {};
    const relevant = GMAS_SUBJECTS.map((s) => stats[s]).filter((s) => s && s.total > 0);
    if (relevant.length === 0) return 'Needs Practice';

    const totalAnswered = relevant.reduce((sum, s) => sum + s.total, 0);
    if (totalAnswered < 10) return 'Needs Practice';

    const weightedAccuracy = relevant.reduce((sum, s) => sum + accuracyOf(s) * s.total, 0) / totalAnswered;

    if (weightedAccuracy >= 0.7) return 'Ready';
    if (weightedAccuracy >= 0.5) return 'Almost Ready';
    return 'Needs Practice';
  },

  buildSubjectBreakdown(profile) {
    const stats = profile.subjectStats || {};
    return Object.entries(stats).map(([subject, data]) => {
      const accuracy = accuracyOf(data);
      return {
        subject,
        accuracy,
        stars: profile.stars || 0,
        badges: (profile.badges || []).length,
        timeSpent: Math.round((data.timeSpentMs || 0) / 60000),
        strength: accuracy >= 0.7,
        needsWork: accuracy <= 0.5,
      };
    });
  },
};
