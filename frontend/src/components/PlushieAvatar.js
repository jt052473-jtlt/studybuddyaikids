import { voiceController } from '../core/voiceController.js';

export class PlushieAvatar {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
    this.activePlushie = null;
    this.isSpeaking = false;

    voiceController.addEventListener('statechange', (e) => {
      this.isSpeaking = (e.detail.newState === voiceController.constructor.STATES.SPEAKING);
      this.updateSpeechState();
    });
  }

  setPlushie(plushie) {
    this.activePlushie = plushie;
    this.render();
  }

  updateSpeechState() {
    const card = this.container ? this.container.closest('.plushie-card') : null;
    if (card) {
      if (this.isSpeaking) {
        card.classList.add('plushie-talking');
      } else {
        card.classList.remove('plushie-talking');
      }
    }
  }

  render() {
    if (!this.container || !this.activePlushie) return;

    const p = this.activePlushie;
    const svgContent = this._generateKawaiiSVG(p);

    this.container.innerHTML = `
      <div class="plushie-svg-wrapper plushie-floating">
        ${svgContent}
      </div>
      <div class="plushie-name">${p.name}</div>
      <div class="plushie-role">${p.favoriteSubject}</div>
      <div class="plushie-greeting">"${p.greeting}"</div>
    `;
  }

  _generateKawaiiSVG(p) {
    const primary = p.primaryColor || '#FF8C00';
    const accent = p.accentColor || '#FFA500';

    let earFeatures = `<circle cx="30" cy="30" r="18" fill="${primary}" /><circle cx="150" cy="30" r="18" fill="${primary}" />`;

    if (p.avatarKey === 'tiggy' || p.avatarKey === 'leo') {
      earFeatures += `<path d="M 60 40 Q 90 20 120 40" stroke="#0F172A" stroke-width="4" fill="none" />`;
    } else if (p.avatarKey === 'flutter') {
      earFeatures = `<ellipse cx="25" cy="40" rx="25" ry="40" fill="${accent}" opacity="0.8" /><ellipse cx="155" cy="40" rx="25" ry="40" fill="${accent}" opacity="0.8" />`;
    } else if (p.avatarKey === 'buzz') {
      earFeatures = `<path d="M 60 20 L 40 2" stroke="#0F172A" stroke-width="4" /><circle cx="40" cy="2" r="6" fill="${accent}" /><path d="M 120 20 L 140 2" stroke="#0F172A" stroke-width="4" /><circle cx="140" cy="2" r="6" fill="${accent}" />`;
    }

    return `
      <svg viewBox="0 0 180 180" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
        <!-- Ears / Horns / Wings -->
        ${earFeatures}

        <!-- Main Head Shape -->
        <circle cx="90" cy="95" r="65" fill="${primary}" />
        <ellipse cx="90" cy="105" rx="45" ry="35" fill="#FFF" opacity="0.95" />

        <!-- Kawaii Happy Eyes -->
        <circle cx="68" cy="85" r="9" fill="#0F172A" />
        <circle cx="112" cy="85" r="9" fill="#0F172A" />
        <circle cx="71" cy="82" r="3.5" fill="#FFFFFF" />
        <circle cx="115" cy="82" r="3.5" fill="#FFFFFF" />

        <!-- Cute Rosy Cheeks -->
        <circle cx="52" cy="98" r="9" fill="#F472B6" opacity="0.55" />
        <circle cx="128" cy="98" r="9" fill="#F472B6" opacity="0.55" />

        <!-- Cute Little Nose -->
        <ellipse cx="90" cy="93" rx="5" ry="3.5" fill="#0F172A" />

        <!-- Animated Lip-Sync Mouth -->
        <g class="plushie-mouth">
          <path d="M 78 104 Q 90 118 102 104" stroke="#0F172A" stroke-width="4" stroke-linecap="round" fill="none" />
        </g>
      </svg>
    `;
  }
}
