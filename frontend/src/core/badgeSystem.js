const BADGE_DEFS = [
  { id: 'first_correct', label: '⭐ First Star!', icon: '🌟', check: (p) => (p.stars || 0) >= 10 },
  { id: 'streak_3', label: '🔥 On a Roll (3 Streak)', icon: '🔥', check: (p, ctx) => ctx.streak === 3 },
  { id: 'streak_10', label: '⚡ Unstoppable (10 Streak)', icon: '⚡', check: (p, ctx) => ctx.streak === 10 },
  { id: 'stars_100', label: '👑 Star Master (100 Stars)', icon: '👑', check: (p) => (p.stars || 0) >= 100 },
  { id: 'gallery_3', label: '🎨 Little Artist (3 Artworks)', icon: '🎨', check: (p) => (p.gallery || []).length >= 3 },
];

export const badgeSystem = {
  checkMilestones(profile, ctx = {}) {
    const earned = new Set(profile.badges || []);
    const newlyEarned = [];
    for (const def of BADGE_DEFS) {
      if (!earned.has(def.id) && def.check(profile, { streak: ctx.streak, ...ctx })) {
        newlyEarned.push(def.id);
      }
    }
    return newlyEarned;
  },
  labelFor(id) {
    const b = BADGE_DEFS.find((item) => item.id === id);
    return b ? `${b.icon} ${b.label}` : id;
  },
  allBadges() {
    return BADGE_DEFS;
  }
};
