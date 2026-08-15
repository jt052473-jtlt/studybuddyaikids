const AGE_BRACKETS = [
  { label: '5–7 years old',   age: 6,  gradeBand: 'k-5' },
  { label: '8–10 years old',  age: 9,  gradeBand: 'k-5' },
  { label: '11–13 years old', age: 12, gradeBand: '6-8' },
  { label: '14–18 years old', age: 16, gradeBand: '9-12' },
];

const defaultProfile = {
  username: '',
  parentEmail: '',
  avatar: '',
  isGuest: false,
  age: null,
  gradeBand: null,
  stars: 0,
  badges: [],
  lastSubject: null,
  lastQuestionIndex: 0,
  lastActivityDate: null,
  drawingState: null,
  coloringState: null,
  gallery: [],
  subjectStats: {},
  weeklyActivity: {
    monday: 0, tuesday: 0, wednesday: 0, thursday: 0,
    friday: 0, saturday: 0, sunday: 0,
  },
  gmasStats: null,
  lastGmasGrade: null,
};

export const profileManager = {
  loadProfile() {
    if (typeof localStorage === 'undefined') return null;
    const raw = localStorage.getItem('studybuddy_profile');
    if (!raw) return null;
    try {
      return { ...defaultProfile, ...JSON.parse(raw) };
    } catch {
      return null;
    }
  },
  saveProfile(profile) {
    if (typeof localStorage === 'undefined') return false;
    try {
      localStorage.setItem('studybuddy_profile', JSON.stringify(profile));
      return true;
    } catch (err) {
      console.error('Profile save failed:', err);
      if (profile.gallery && profile.gallery.length > 0) {
        profile.gallery = profile.gallery.slice(-Math.max(0, profile.gallery.length - 3));
        try {
          localStorage.setItem('studybuddy_profile', JSON.stringify(profile));
          return true;
        } catch (retryErr) {
          console.error('Save still failing after gallery trim:', retryErr);
          return false;
        }
      }
      return false;
    }
  },
  clearProfile() {
    if (typeof localStorage === 'undefined') return;
    localStorage.removeItem('studybuddy_profile');
  },
  createDefaultProfile() {
    return { ...defaultProfile };
  },
};

export function ensureSubjectStats(profile, subject) {
  if (!profile.subjectStats) profile.subjectStats = {};
  const subjKey = subject || 'math';
  if (!profile.subjectStats[subjKey]) {
    profile.subjectStats[subjKey] = {
      correct: 0,
      total: 0,
      hints: 0,
      skips: 0,
      totalResponseTimeMs: 0,
      timeSpentMs: 0,
      lastPracticed: null,
    };
  }
  return profile.subjectStats[subjKey];
}

export function escapeHtml(str) {
  if (typeof document !== 'undefined') {
    const div = document.createElement('div');
    div.textContent = str == null ? '' : String(str);
    return div.innerHTML;
  }
  return String(str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

const GALLERY_ITEM_MAX_BYTES = 150000;

export function addGalleryItem(profile, item) {
  const approxBytes = (item.dataURL || '').length;
  if (approxBytes > GALLERY_ITEM_MAX_BYTES) {
    console.warn('Gallery item too large:', approxBytes, 'bytes');
    return false;
  }
  profile.gallery = profile.gallery || [];
  profile.gallery.push(item);
  return true;
}

export function gradeBandForAge(bracketIndex) {
  const bracket = AGE_BRACKETS[bracketIndex];
  return bracket ? { age: bracket.age, gradeBand: bracket.gradeBand } : null;
}

export { AGE_BRACKETS };
