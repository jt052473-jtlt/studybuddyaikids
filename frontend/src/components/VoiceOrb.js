import { voiceController } from '../core/voiceController.js';
import { localizationEngine } from '../core/localizationEngine.js';
import { audioEngine } from '../core/audioEngine.js';

export class VoiceOrb {
  constructor(containerId) {
    this.container = typeof containerId === 'string' ? document.getElementById(containerId) : containerId;
    this.currentTranscript = '';
    this.isMuted = false;

    this.render();
    this._bindEvents();
  }

  render() {
    if (!this.container) return;

    const state = voiceController.state;
    let orbClass = 'disabled';
    let statusText = localizationEngine.t('micOff', {}, 'Microphone off');
    let orbIcon = '🎙️';

    if (state === 'LISTENING' || state === voiceController.constructor.STATES?.LISTENING) {
      orbClass = 'listening';
      statusText = localizationEngine.t('listening', {}, 'Listening... Speak now!');
      orbIcon = '👂';
    } else if (state === 'SPEAKING' || state === 'BUFFERING' || state === voiceController.constructor.STATES?.SPEAKING) {
      orbClass = 'speaking';
      statusText = localizationEngine.t('speaking', {}, 'Plushie is speaking...');
      orbIcon = '🗣️';
    } else if (state === 'PAUSED' || state === voiceController.constructor.STATES?.PAUSED) {
      orbClass = 'paused';
      statusText = localizationEngine.t('paused', {}, 'Voice paused');
      orbIcon = '⏸️';
    }

    this.container.innerHTML = `
      <div class="orb-info">
        <div class="voice-orb ${orbClass}" id="btn-voice-orb-toggle" title="Click to toggle mic">
          ${orbIcon}
        </div>
        <div class="orb-details">
          <div class="orb-status-title" id="orb-status-text">${statusText}</div>
          <div class="orb-transcript" id="orb-transcript-text">
            ${this.currentTranscript || 'Commands: "help me", "say it again", "make me laugh", "hold on"'}
          </div>
        </div>
      </div>
      <div class="orb-actions">
        <button class="orb-btn" id="btn-orb-pause">
          ${state === 'PAUSED' ? '▶️ Resume' : '⏸️ Pause'}
        </button>
        <button class="orb-btn" id="btn-orb-joke">😄 Joke</button>
      </div>
    `;
  }

  _bindEvents() {
    voiceController.addEventListener('statechange', (e) => {
      this.render();
    });
    voiceController.addEventListener('state:change', (e) => {
      this.render();
    });

    voiceController.addEventListener('answer:received', (e) => {
      this.currentTranscript = e.detail.interim || e.detail.final || e.detail.transcript || '';
      const elem = document.getElementById('orb-transcript-text');
      if (elem) elem.textContent = this.currentTranscript;
    });

    if (this.container) {
      this.container.addEventListener('click', (e) => {
        if (e.target.closest('#btn-voice-orb-toggle')) {
          audioEngine.playPop();
          if (voiceController.state === 'LISTENING') {
            voiceController.stopListening();
          } else {
            voiceController.startListening();
          }
        } else if (e.target.closest('#btn-orb-pause')) {
          audioEngine.playPop();
          voiceController.togglePause();
        } else if (e.target.closest('#btn-orb-joke')) {
          audioEngine.playPop();
          voiceController.dispatchEvent(new CustomEvent('kidcommand', { detail: { action: 'joke' } }));
        }
      });
    }
  }
}

export function createVoiceOrb() {
  const el = document.createElement('div');
  el.className = 'voice-orb-wrapper';
  new VoiceOrb(el);
  return el;
}

export function setVoiceOrbState(orbEl, stateName) {
  if (!orbEl) return;
  const iconEl = orbEl.querySelector('.voice-orb');
  if (iconEl) {
    iconEl.className = `voice-orb ${stateName}`;
  }
}
