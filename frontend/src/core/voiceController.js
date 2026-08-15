/**
 * voiceController.js
 * StudyBuddy AI Kids — Hands-Free Voice Finite State Machine
 *
 * Drives the full voice loop:
 *   IDLE -> SPEAKING -> BUFFERING -> LISTENING -> EVALUATING -> (FEEDBACK) -> next question
 * with a PAUSED state reachable from SPEAKING or LISTENING via kid interrupt commands.
 *
 * Fixes the root cause identified on the Epic-focused StudyBuddy build (Ghost Mode):
 * no continuous event loop meant questions didn't auto-speak, answers weren't
 * captured, and there was no auto-advance. This controller owns the whole loop —
 * the app never manually pokes the mic or the speaker.
 *
 * No build step. Works with the browser's native SpeechSynthesis / SpeechRecognition.
 */

// ---------------------------------------------------------------------------
// 1. Age-band tuning table
// ---------------------------------------------------------------------------
export const AGE_BANDS = {
  'k-2': {
    label: 'K–2 (ages 5–7)',
    rate: 0.75,                 // slower speech synthesis
    pitch: 1.05,
    silenceTimeoutMs: 3500,     // base wait before treating silence as "done talking"
    maxSilenceTimeoutMs: 4500,  // ceiling after adaptive extension
    confidenceFloor: 0.35,      // very forgiving — early readers/speakers
    ttsToSttBufferMs: 300,      // gap between TTS ending and mic opening
    retryLimit: 3,              // low-confidence re-prompts before offering a hint
    silenceExtensionMs: 500,    // how much extra time each retry grants
  },
  '3-5': {
    label: '3–5 (ages 8–10)',
    rate: 0.85,
    pitch: 1.0,
    silenceTimeoutMs: 2500,
    maxSilenceTimeoutMs: 3500,
    confidenceFloor: 0.40,
    ttsToSttBufferMs: 250,
    retryLimit: 2,
    silenceExtensionMs: 400,
  },
  '6-12': {
    label: '6–12 (ages 11–18)',
    rate: 1.0,
    pitch: 1.0,
    silenceTimeoutMs: 1800,
    maxSilenceTimeoutMs: 2500,
    confidenceFloor: 0.55,      // older kids get held to a tighter bar
    ttsToSttBufferMs: 150,
    retryLimit: 2,
    silenceExtensionMs: 300,
  },
};

export const GRADE_BAND_DEFAULTS = {
  'k-5': 'k-2',
  'elementary_k5': 'k-2',
  '6-8': '3-5',
  'middle_68': '3-5',
  '9-12': '6-12',
  'high_912': '6-12',
};

export function resolveAgeBand({ gradeBand, childAge } = {}) {
  if (childAge != null) {
    if (childAge <= 7) return 'k-2';
    if (childAge <= 10) return '3-5';
    return '6-12';
  }
  return GRADE_BAND_DEFAULTS[gradeBand] || '3-5';
}

// ---------------------------------------------------------------------------
// 2. Kid interrupt-command grammar
// ---------------------------------------------------------------------------
export const KID_COMMANDS = [
  { intent: 'pause',   patterns: [/\bhold on\b/i, /\bbreak time\b/i, /\bwait\b/i] },
  { intent: 'repeat',  patterns: [/\btell me again\b/i, /\bsay it again\b/i, /\bwhat\?\b/i, /\brepeat\b/i] },
  { intent: 'hint',    patterns: [/\bhelp me\b/i, /\bgive me a clue\b/i, /\bi need help\b/i, /\bhint\b/i] },
  { intent: 'skip',    patterns: [/\bnext one\b/i, /\bskip\b/i, /\bnext question\b/i] },
  { intent: 'joke',    patterns: [/\bmake me laugh\b/i, /\btell me a joke\b/i, /\bjoke\b/i] },
  { intent: 'resume',  patterns: [/\bi'?m back\b/i, /\bkeep going\b/i, /\blet'?s go\b/i, /\bresume\b/i] },
];

export function detectCommand(transcript) {
  for (const { intent, patterns } of KID_COMMANDS) {
    if (patterns.some((re) => re.test(transcript))) return intent;
  }
  return null;
}

// ---------------------------------------------------------------------------
// 3. The FSM
// ---------------------------------------------------------------------------
export const STATES = Object.freeze({
  IDLE: 'IDLE',
  SPEAKING: 'SPEAKING',
  BUFFERING: 'BUFFERING',
  LISTENING: 'LISTENING',
  EVALUATING: 'EVALUATING',
  PAUSED: 'PAUSED',
});

export class VoiceController extends EventTarget {
  constructor(opts = {}) {
    super();
    this.ageBandKey = resolveAgeBand(opts);
    this.tuning = AGE_BANDS[this.ageBandKey];
    this.lang = opts.lang || 'en-US';
    this.pitchModifier = 1.0;

    this.state = STATES.IDLE;
    this._prePauseState = null;
    this._retryCount = 0;
    this._currentSilenceTimeoutMs = this.tuning.silenceTimeoutMs;
    this._pendingQuestion = null;

    this._synth = (typeof window !== 'undefined' && window.speechSynthesis) || null;
    const SR = (typeof window !== 'undefined') &&
      (window.SpeechRecognition || window.webkitSpeechRecognition);
    this._recognition = SR ? new SR() : null;
    if (this._recognition) {
      this._recognition.continuous = false;
      this._recognition.interimResults = true;
      this._recognition.lang = this.lang;
      this._wireRecognitionEvents();
    }

    this._silenceTimer = null;
  }

  // -- Backward Compatibility Helpers for UI Integration --
  static get STATES() {
    return STATES;
  }

  setPitchModifier(pitch) {
    this.pitchModifier = pitch || 1.0;
  }

  setAgeBand(key) {
    const validKey = GRADE_BAND_DEFAULTS[key] || key;
    if (!AGE_BANDS[validKey]) return;
    this.ageBandKey = validKey;
    this.tuning = AGE_BANDS[validKey];
    this._currentSilenceTimeoutMs = this.tuning.silenceTimeoutMs;
  }

  askQuestion(text, onAnswer, options = {}) {
    if (options.lang) this.lang = options.lang;
    this._pendingQuestion = { text, onAnswer };
    this._retryCount = 0;
    this._currentSilenceTimeoutMs = this.tuning.silenceTimeoutMs;
    this._speak(text, () => this._enterBuffering());
  }

  speak(text, lang = 'en-US', cb = null) {
    if (lang) this.lang = lang;
    this.say(text, cb);
  }

  startListening(lang = 'en-US') {
    if (lang) this.lang = lang;
    this._enterListening();
  }

  stopListening() {
    this._clearSilenceTimer();
    this._safeStopRecognition();
    if (this.state === STATES.LISTENING) {
      this._setState(STATES.IDLE);
    }
  }

  togglePause() {
    if (this.state === STATES.PAUSED) {
      this.resume();
    } else {
      this.pause();
    }
  }

  repeatQuestion() {
    if (!this._pendingQuestion) return;
    this._setState(STATES.SPEAKING);
    this._speak(this._pendingQuestion.text, () => this._enterBuffering());
  }

  sayThenResumeListening(text) {
    this._setState(STATES.SPEAKING);
    this._speak(text, () => this._enterBuffering());
  }

  say(text, cb) {
    this._setState(STATES.SPEAKING);
    this._speak(text, () => {
      this._setState(STATES.IDLE);
      if (cb) cb();
    });
  }

  pause() {
    if (this.state === STATES.PAUSED) return;
    this._prePauseState = this.state;
    if (this._synth) this._synth.cancel();
    if (this._recognition) this._safeStopRecognition();
    this._clearSilenceTimer();
    this._setState(STATES.PAUSED);
    this._emit('paused');
  }

  resume() {
    if (this.state !== STATES.PAUSED) return;
    const target = this._prePauseState || STATES.IDLE;
    this._prePauseState = null;
    if (target === STATES.LISTENING) {
      this._enterListening();
    } else if (target === STATES.SPEAKING && this._pendingQuestion) {
      this.repeatQuestion();
    } else {
      this._setState(STATES.IDLE);
    }
    this._emit('resumed');
  }

  teardown() {
    if (this._synth) this._synth.cancel();
    if (this._recognition) this._safeStopRecognition();
    this._clearSilenceTimer();
    this._setState(STATES.IDLE);
  }

  // -- internal: TTS ---------------------------------------------------------

  _speak(text, onEnd) {
    this._setState(STATES.SPEAKING);
    this._emit('question:asked', { text });
    if (!this._synth) {
      onEnd();
      return;
    }
    this._synth.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.rate = this.tuning.rate;
    utter.pitch = Math.max(0.8, Math.min(1.5, this.tuning.pitch * (this.pitchModifier || 1.0)));
    utter.lang = this.lang;
    utter.onend = onEnd;
    utter.onerror = onEnd;
    this._synth.speak(utter);
  }

  // -- internal: buffer -> listen ---------------------------------------------

  _enterBuffering() {
    this._setState(STATES.BUFFERING);
    setTimeout(() => this._enterListening(), this.tuning.ttsToSttBufferMs);
  }

  _enterListening() {
    this._setState(STATES.LISTENING);
    this._emit('listening:start');
    if (!this._recognition) {
      this._log('No SpeechRecognition available in this environment.');
      return;
    }
    this._armSilenceTimer();
    try {
      this._recognition.lang = this.lang;
      this._recognition.start();
    } catch (err) {
      // start() throws if already started; safe to ignore.
    }
  }

  _armSilenceTimer() {
    this._clearSilenceTimer();
    this._silenceTimer = setTimeout(() => this._onSilenceTimeout(), this._currentSilenceTimeoutMs);
  }

  _clearSilenceTimer() {
    if (this._silenceTimer) {
      clearTimeout(this._silenceTimer);
      this._silenceTimer = null;
    }
  }

  _onSilenceTimeout() {
    if (this.state !== STATES.LISTENING) return;
    this._safeStopRecognition();
    this._retryCount += 1;
    if (this._retryCount <= this.tuning.retryLimit) {
      this._currentSilenceTimeoutMs = Math.min(
        this._currentSilenceTimeoutMs + this.tuning.silenceExtensionMs,
        this.tuning.maxSilenceTimeoutMs
      );
      this._emit('listening:retry', { attempt: this._retryCount });
      this.sayThenResumeListening(this._pendingQuestion ? this._pendingQuestion.text : "Could you repeat that?");
    } else {
      this._emit('listening:timeout');
      if (this._pendingQuestion && typeof this._pendingQuestion.onAnswer === 'function') {
        this._pendingQuestion.onAnswer(null, 0, { reason: 'timeout' });
      }
      this._setState(STATES.IDLE);
    }
  }

  // -- internal: STT ----------------------------------------------------------

  _wireRecognitionEvents() {
    this._recognition.onresult = (event) => {
      let interim = '';
      let final = '';
      let confidence = 0;
      for (let i = event.resultIndex; i < event.results.length; i++) {
        const result = event.results[i];
        const transcript = result[0].transcript;
        if (result[0].confidence !== undefined && result[0].confidence > 0) {
          confidence = result[0].confidence;
        }
        if (result.isFinal) {
          final += transcript;
        } else {
          interim += transcript;
        }
      }

      const liveText = (final || interim).trim();

      // Emit answer:received for UI transcript logging
      this._emit('answer:received', { interim, final, confidence });

      if (liveText) {
        const command = detectCommand(liveText);
        if (command) {
          this._handleCommand(command);
          return;
        }
      }

      if (final) {
        this._clearSilenceTimer();
        this._handleFinalTranscript(final.trim(), confidence);
      } else if (interim) {
        this._armSilenceTimer();
      }
    };

    this._recognition.onerror = (event) => {
      if (event.error === 'no-speech') {
        return;
      }
      this._emit('error', { source: 'recognition', error: event.error });
    };

    this._recognition.onend = () => {
      // Recognizer ended naturally
    };
  }

  _handleFinalTranscript(transcript, confidence) {
    this._setState(STATES.EVALUATING);

    if (confidence < this.tuning.confidenceFloor) {
      this._retryCount += 1;
      if (this._retryCount <= this.tuning.retryLimit) {
        this._emit('answer:low_confidence', { transcript, confidence, attempt: this._retryCount });
        this.sayThenResumeListening("I didn't quite catch that — can you say it one more time?");
        return;
      }
    }

    const pending = this._pendingQuestion;
    this._pendingQuestion = null;
    this._setState(STATES.IDLE);
    if (pending && typeof pending.onAnswer === 'function') {
      pending.onAnswer(transcript, confidence, { reason: 'final' });
    }
  }

  _handleCommand(intent) {
    this._clearSilenceTimer();
    this._safeStopRecognition();
    this._emit('command:detected', { intent });
    this._emit('kidcommand', { action: intent });

    switch (intent) {
      case 'pause':
        this.pause();
        break;
      case 'repeat':
        this._retryCount = 0;
        this.repeatQuestion();
        break;
      case 'hint':
        this._emit('hint:requested');
        break;
      case 'skip':
        if (this._pendingQuestion && typeof this._pendingQuestion.onAnswer === 'function') {
          this._pendingQuestion.onAnswer(null, 0, { reason: 'skip' });
        }
        this._pendingQuestion = null;
        this._setState(STATES.IDLE);
        break;
      case 'joke':
        this._emit('joke:requested');
        break;
      case 'resume':
        this.resume();
        break;
      default:
        break;
    }
  }

  _safeStopRecognition() {
    try { this._recognition && this._recognition.stop(); } catch (err) { /* no-op */ }
  }

  // -- state/events -----------------------------------------------------------

  _setState(next) {
    const prev = this.state;
    this.state = next;
    this._emit('state:change', { from: prev, to: next });
    this._emit('statechange', { oldState: prev, newState: next });
  }

  _emit(type, detail = {}) {
    this.dispatchEvent(new CustomEvent(type, { detail }));
  }

  _log(msg) {
    if (typeof console !== 'undefined') console.debug('[VoiceController]', msg);
  }
}

export const voiceController = new VoiceController();

if (typeof window !== 'undefined') {
  window.StudyBuddyVoice = { VoiceController, AGE_BANDS, GRADE_BAND_DEFAULTS, resolveAgeBand, detectCommand, STATES, voiceController };
}
