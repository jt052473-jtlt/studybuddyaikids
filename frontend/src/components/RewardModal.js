import { audioEngine } from '../core/audioEngine.js';
import { voiceController } from '../core/voiceController.js';

export class RewardModal {
  constructor(containerId) {
    this.container = typeof containerId === 'string' ? document.getElementById(containerId) : containerId;
    this.rewardData = null;
    this.isOpen = false;
  }

  show(rewardObj) {
    this.rewardData = rewardObj;
    this.isOpen = true;
    this.render();
  }

  hide() {
    this.isOpen = false;
    this.render();
  }

  render() {
    if (!this.container) return;

    if (!this.isOpen || !this.rewardData) {
      this.container.innerHTML = '';
      return;
    }

    const { mysteryBox } = this.rewardData;
    const sticker = mysteryBox ? mysteryBox.sticker : { name: "Star Achiever", icon: "⭐", description: "Awesome learning effort!", tier: "Common" };

    this.container.innerHTML = `
      <div class="modal-overlay active" id="reward-modal-overlay">
        <div class="confetti-container" id="confetti-holder"></div>
        <div class="reward-modal-card">
          <h2>🎉 Mystery Box Unlocked! 🎉</h2>
          <div class="mystery-box-graphic box-shaking" id="btn-open-box">
            🎁
          </div>
          <div class="sticker-reveal-card">
            <div class="sticker-icon">${sticker.icon}</div>
            <div class="sticker-title">${sticker.name} (${sticker.tier})</div>
            <div class="sticker-desc">${sticker.description}</div>
            <div style="font-weight:700; color:#10B981; margin-top:8px;">
              +${mysteryBox ? mysteryBox.starBonus : 15} Bonus Stars!
            </div>
          </div>
          <button class="btn-primary" id="btn-close-reward">Awesome! 🚀</button>
        </div>
      </div>
    `;

    this._triggerEffects();
    this._bindEvents();
  }

  _triggerEffects() {
    audioEngine.playFanfare();
    voiceController.speak("Congratulations! You unlocked an awesome mystery box reward!");
    showConfetti();
  }

  _bindEvents() {
    const closeBtn = document.getElementById('btn-close-reward');
    if (closeBtn) {
      closeBtn.addEventListener('click', () => {
        audioEngine.playPop();
        this.hide();
      });
    }
  }
}

export function showConfetti() {
  const holder = document.getElementById('confetti-holder') || document.body;
  const colors = ['#10B981', '#0EA5E9', '#F59E0B', '#EC4899', '#8B5CF6'];
  for (let i = 0; i < 40; i++) {
    const p = document.createElement('div');
    p.className = 'confetti-piece';
    p.style.position = 'fixed';
    p.style.top = '0';
    p.style.left = `${Math.random() * 100}%`;
    p.style.width = '10px';
    p.style.height = '10px';
    p.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
    p.style.zIndex = '9999';
    p.style.animation = 'confettiFall 2.5s linear forwards';
    p.style.animationDelay = `${Math.random() * 0.5}s`;
    holder.appendChild(p);
    setTimeout(() => p.remove(), 3000);
  }
}
