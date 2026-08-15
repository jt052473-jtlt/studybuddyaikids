import { voiceController, VoiceController } from './core/voiceController.js';
import { audioEngine, AudioEngine } from './core/audioEngine.js';
import { localizationEngine, loadLanguage, t } from './core/localizationEngine.js';
import { profileManager, gradeBandForAge, AGE_BRACKETS, ensureSubjectStats } from './core/profileManager.js';
import { starSystem } from './core/starSystem.js';
import { badgeSystem } from './core/badgeSystem.js';
import { showBuddyBoostBubble } from './components/BuddyBoostBubble.js';
import { VoiceOrb, setVoiceOrbState } from './components/VoiceOrb.js';
import { RewardModal, showConfetti } from './components/RewardModal.js';
import { QuestionCard } from './components/QuestionCard.js';
import { renderParentDashboard } from './components/ParentDashboardScreen.js';
import { renderParentGate } from './components/ParentGateScreen.js';

/* SAFE VIEWPORT HEIGHT (Mobile fix with keyboard & orientation handling) */
function updateVH() {
  document.documentElement.style.setProperty('--vh', window.innerHeight * 0.01 + 'px');
}
window.addEventListener('resize', updateVH);
window.addEventListener('orientationchange', updateVH);
if (window.visualViewport) {
  window.visualViewport.addEventListener('resize', updateVH);
}
updateVH();

/* Global Screen Switcher */
window.switchScreen = function (id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  const el = document.getElementById(id);
  if (el) el.classList.add('active');
};

const DAY_NAMES = ['sunday','monday','tuesday','wednesday','thursday','friday','saturday'];

let profile = null;
let voice = null;
let audio = null;
let questions = [];
let currentIndex = 0;
let score = 0;
let streak = 0;
let questionAskedAt = null;
let hintsThisQuestion = 0;
let questionCardComp = null;
let rewardModalComp = null;

// -- Onboarding UI Wiring -------------------------------------------------

function goToLoginChoice() {
  window.switchScreen('login-choice-screen');
}

document.getElementById('btn-create-profile')?.addEventListener('click', () => {
  window.switchScreen('create-profile-screen');
});

document.getElementById('btn-profile-continue')?.addEventListener('click', () => {
  profile = profileManager.createDefaultProfile();
  profile.username = document.getElementById('child-username').value.trim() || 'Buddy';
  profile.parentEmail = document.getElementById('parent-email').value.trim();
  profile.isGuest = false;
  profileManager.saveProfile(profile);
  window.switchScreen('age-grade-screen');
});

document.getElementById('btn-guest-mode')?.addEventListener('click', () => {
  window.switchScreen('guest-screen');
});

document.getElementById('btn-guest-continue')?.addEventListener('click', () => {
  profile = profileManager.createDefaultProfile();
  profile.username = 'Guest';
  profile.isGuest = true;
  profileManager.saveProfile(profile);
  window.switchScreen('age-grade-screen');
});

// Render Age Brackets
const ageGrid = document.getElementById('age-bracket-grid');
if (ageGrid) {
  ageGrid.innerHTML = '';
  AGE_BRACKETS.forEach((bracket, i) => {
    const btn = document.createElement('button');
    btn.className = 'action-button secondary';
    btn.textContent = bracket.label;
    btn.addEventListener('click', () => {
      audioEngine.playPop();
      const result = gradeBandForAge(i);
      profile.age = result.age;
      profile.gradeBand = result.gradeBand;
      profileManager.saveProfile(profile);
      window.switchScreen('avatar-screen');
    });
    ageGrid.appendChild(btn);
  });
}

// Avatar Grid Selection
document.querySelectorAll('.avatar-card').forEach((card) => {
  card.addEventListener('click', () => {
    audioEngine.playPop();
    document.querySelectorAll('.avatar-card').forEach((c) => c.style.borderColor = 'transparent');
    card.style.borderColor = '#6C63FF';
    profile.avatar = card.dataset.avatar;
  });
});

document.getElementById('btn-avatar-continue')?.addEventListener('click', () => {
  if (!profile.avatar) {
    profile.avatar = 'barnaby';
  }
  profileManager.saveProfile(profile);
  beginSession(profile);
});

document.getElementById('btn-resume')?.addEventListener('click', () => {
  if (profile) beginSession(profile);
});

document.getElementById('btn-restart')?.addEventListener('click', () => {
  profileManager.clearProfile();
  profile = null;
  goToLoginChoice();
});

// Parent Dashboard Entry with Parent Gate
document.getElementById('btn-parent-dashboard')?.addEventListener('click', () => {
  window.switchScreen('parent-gate-screen');
  renderParentGate(() => {
    window.switchScreen('parent-dashboard-screen');
    renderParentDashboard();
  });
});

// Practice Suggestion Event Listener
window.addEventListener('startSuggestedPractice', (e) => {
  const { subject, grade } = e.detail;
  window.switchScreen('screen-question');
  loadQuestionsForSubject(grade || (profile ? profile.gradeBand : 'k-5'), subject);
});

// -- Session Execution -----------------------------------------------------

async function beginSession(loadedProfile) {
  profile = loadedProfile;
  await loadLanguage('en');

  voice = new VoiceController({ gradeBand: profile.gradeBand, childAge: profile.age });
  audio = new AudioEngine();
  window.voice = voice;

  const orbHolder = document.getElementById('voice-orb-container');
  if (orbHolder) {
    new VoiceOrb(orbHolder);
  }

  const cardHolder = document.getElementById('question-card-container');
  if (cardHolder) {
    questionCardComp = new QuestionCard(
      cardHolder,
      (qId, ans) => handleAnswerSubmit(qId, ans),
      (q) => handleHintRequest(q)
    );
  }

  rewardModalComp = new RewardModal('reward-modal-container');

  voice.addEventListener('state:change', (e) => {
    const state = e.detail.to;
    console.log('[App] FSM State:', state);
  });

  voice.addEventListener('hint:requested', () => {
    hintsThisQuestion++;
    const q = questions[currentIndex];
    handleHintRequest(q);
  });

  voice.addEventListener('joke:requested', () => {
    const jokes = [
      "Why was six afraid of seven? Because seven eight nine!",
      "Why can't you trust atoms? Because they make up everything!",
      "What did one cell say to his sister cell when she stepped on his toe? Mitosis!"
    ];
    const randomJoke = jokes[Math.floor(Math.random() * jokes.length)];
    voice.sayThenResumeListening(randomJoke);
  });

  currentIndex = profile.lastQuestionIndex || 0;
  score = 0;
  streak = 0;

  _bindDOMEvents();

  const subject = profile.lastSubject || 'math';
  await loadQuestionsForSubject(profile.gradeBand, subject);

  window.switchScreen('screen-question');
}

async function loadQuestionsForSubject(gradeBand, subject) {
  try {
    const url = `/api/questions?grade=${gradeBand}&subject=${subject}&lang=en`;
    const res = await fetch(url);
    const json = await res.json();
    questions = json.questions || json || [];

    if (questions.length > 0) {
      if (currentIndex >= questions.length) currentIndex = 0;
      askCurrentQuestion();
    } else {
      if (questionCardComp) {
        questionCardComp.setQuestion({
          id: 'dummy',
          subject: subject,
          gradeBand: gradeBand,
          text: `No questions found for ${subject.toUpperCase()}. Let's select another grade or subject!`,
          choices: ['Math', 'Science', 'Reading', 'History', 'STEM', 'GMAS'],
          answer: 'Math'
        });
      }
    }
  } catch (err) {
    console.error('[App] Failed to load questions:', err);
  }
}

function askCurrentQuestion() {
  if (currentIndex >= questions.length) {
    voice.say(`Session complete — you got ${score} out of ${questions.length}! Great job!`);
    window.switchScreen('screen-rewards');
    return;
  }
  const q = questions[currentIndex];
  if (questionCardComp) {
    questionCardComp.setQuestion(q);
  }

  const qText = document.getElementById('question-text');
  const chipText = document.getElementById('subject-chip');
  if (qText) qText.textContent = q.text || q.question;
  if (chipText) chipText.textContent = q.subject ? q.subject.toUpperCase() : 'MATH';

  hintsThisQuestion = 0;
  questionAskedAt = Date.now();

  window.switchScreen('screen-question');
  voice.askQuestion(q.text || q.question, evaluateAndAdvance);
}

async function evaluateAndAdvance(transcript, confidence, meta) {
  const q = questions[currentIndex];
  if (!q) return;

  const responseTimeMs = questionAskedAt ? Date.now() - questionAskedAt : 0;
  const isSkipOrTimeout = meta && (meta.reason === 'timeout' || meta.reason === 'skip');

  // Part D Analytics Instrumentation
  if (profile) {
    const stats = ensureSubjectStats(profile, q.subject);
    stats.total++;
    stats.hints += hintsThisQuestion;
    if (meta && meta.reason === 'skip') stats.skips++;
    if (!isSkipOrTimeout) stats.totalResponseTimeMs += responseTimeMs;
    stats.lastPracticed = Date.now();

    const today = DAY_NAMES[new Date().getDay()];
    profile.weeklyActivity = profile.weeklyActivity || {};
    profile.weeklyActivity[today] = (profile.weeklyActivity[today] || 0) + 1;
    profile.lastActivityDate = Date.now();
  }

  if (isSkipOrTimeout) {
    streak = 0;
    currentIndex++;
    if (profile) {
      profile.lastQuestionIndex = currentIndex;
      profileManager.saveProfile(profile);
    }
    askCurrentQuestion();
    return;
  }

  if (!transcript) {
    currentIndex++;
    askCurrentQuestion();
    return;
  }

  const choices = q.choices || q.options || [];
  const matchedOpt = choices.find(opt => transcript.toLowerCase().includes(opt.toLowerCase()));
  const finalAnswer = matchedOpt || transcript;

  handleAnswerSubmit(q.id, finalAnswer);
}

async function handleAnswerSubmit(questionId, selectedAnswer) {
  const q = questions[currentIndex];
  try {
    const res = await fetch('/api/evaluate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        questionId,
        selectedAnswer,
        gradeBand: profile ? profile.gradeBand : 'k-5',
        currentStreak: streak
      })
    });
    const data = await res.json();

    if (data.isCorrect) {
      audio.playSparkle();
      score++;
      streak++;

      if (profile) {
        const stats = ensureSubjectStats(profile, q ? q.subject : 'math');
        stats.correct++;
        profile.stars = starSystem.award(profile, { correct: true, streak });
        const newBadges = badgeSystem.checkMilestones(profile, { streak });
        if (newBadges.length > 0) {
          profile.badges = profile.badges || [];
          profile.badges.push(...newBadges);
          showBuddyBoostBubble(`Unlocked badge: ${badgeSystem.labelFor(newBadges[0])}!`);
        } else if (streak >= 3) {
          showBuddyBoostBubble();
        }
        profileManager.saveProfile(profile);
      }

      if (streak >= 3 || data.mysteryBox) {
        showConfetti();
      }

      updateStatsUI();

      const fbText = document.getElementById('correct-feedback');
      if (fbText) fbText.textContent = data.feedback || t('correct', {}, 'Great job!');
      window.switchScreen('screen-correct');

      if (data.mysteryBox && rewardModalComp) {
        setTimeout(() => rewardModalComp.show(data), 600);
      }

      setTimeout(() => {
        currentIndex++;
        if (profile) {
          profile.lastQuestionIndex = currentIndex;
          profile.lastSubject = q ? q.subject : 'math';
          profileManager.saveProfile(profile);
        }
        window.switchScreen('screen-question');
        askCurrentQuestion();
      }, 2200);
    } else {
      audio.playEncouragement();
      streak = 0;
      updateStatsUI();

      const fbText = document.getElementById('tryagain-feedback');
      if (fbText) fbText.textContent = data.feedback || t('incorrect', {}, 'Not quite — try again!');
      window.switchScreen('screen-tryagain');

      setTimeout(() => {
        window.switchScreen('screen-question');
        askCurrentQuestion();
      }, 2200);
    }
  } catch (err) {
    console.error('[App] Evaluate error:', err);
  }
}

function handleHintRequest(question) {
  if (!question) return;
  const hintText = question.hint || "Take a close look at the question options!";
  const elem = document.getElementById('hint-text');
  if (elem) elem.textContent = hintText;
  window.switchScreen('screen-hint');
}

function updateStatsUI() {
  const starElem = document.getElementById('reward-stars');
  const streakElem = document.getElementById('reward-streak');
  const scoreDisp = document.getElementById('score-display');
  if (starElem) starElem.textContent = profile ? profile.stars : 0;
  if (streakElem) streakElem.textContent = streak;
  if (scoreDisp) scoreDisp.textContent = `⭐ ${profile ? profile.stars : 0}`;

  const badgesHolder = document.getElementById('badges-container');
  if (badgesHolder && profile && profile.badges) {
    badgesHolder.innerHTML = profile.badges.map(bId => `
      <span class="subject-chip" style="background:#8B5CF6;">${badgeSystem.labelFor(bId)}</span>
    `).join('');
  }
}

function _bindDOMEvents() {
  // GMAS Grade Selection Buttons
  document.querySelectorAll('.gmas-grade-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      audioEngine.playPop();
      const gradeKey = e.target.getAttribute('data-grade');
      if (profile) {
        profile.lastSubject = 'gmas';
        profile.lastQuestionIndex = 0;
        profileManager.saveProfile(profile);
      }

      voice.say(`Let's practice GMAS Grade ${gradeKey.toUpperCase()}!`, () => {
        loadQuestionsForSubject(`gmas_${gradeKey}`, 'gmas');
        window.switchScreen('screen-question');
      });
    });
  });

  // Subject Navigation Chips
  const subjectNav = document.getElementById('subject-nav');
  if (subjectNav) {
    subjectNav.addEventListener('click', (e) => {
      const btn = e.target.closest('.subject-chip');
      if (btn) {
        audioEngine.playPop();
        document.querySelectorAll('.subject-chip').forEach(c => c.classList.remove('active'));
        btn.classList.add('active');
        const subj = btn.getAttribute('data-subject');

        if (subj === 'gmas') {
          voice.say("Which GMAS grade would you like to practice?", () => {
            window.switchScreen('gmas-grade-screen');
          });
        } else {
          if (profile) {
            profile.lastSubject = subj;
            profile.lastQuestionIndex = 0;
            profileManager.saveProfile(profile);
          }
          loadQuestionsForSubject(profile ? profile.gradeBand : 'k-5', subj);
        }
      }
    });
  }
}

// Entry Point Startup Sequence
window.addEventListener('DOMContentLoaded', () => {
  const loaded = profileManager.loadProfile();
  if (loaded && loaded.avatar && loaded.gradeBand) {
    profile = loaded;
    const title = document.getElementById('resume-welcome-title');
    if (title) title.textContent = `Welcome Back, ${profile.username}!`;
    window.switchScreen('resume-screen');
  } else {
    goToLoginChoice();
  }
});
