import { voiceController } from '../core/voiceController.js';
import { localizationEngine } from '../core/localizationEngine.js';
import { audioEngine } from '../core/audioEngine.js';

/**
 * QuestionCard.js — renders a question card inside .screen-content
 * Part B: uses the global CSS classes, no inline styles that break scaling.
 */
export function renderQuestionCard(question, subject) {
  const card = document.createElement('div');
  card.className = 'question-card';
  const qText = typeof question === 'string' ? question : (question.text || question.question || '');
  const qSubj = subject || (typeof question === 'object' && question.subject) || 'Math';
  card.innerHTML = `
    <div class="question-header">
      <span class="subject-chip">${qSubj}</span>
    </div>
    <p class="question-text">${qText}</p>
  `;
  return card;
}

export class QuestionCard {
  constructor(containerId, onAnswerSubmit, onHintRequested) {
    this.container = typeof containerId === 'string' ? document.getElementById(containerId) : containerId;
    this.onAnswerSubmit = onAnswerSubmit;
    this.onHintRequested = onHintRequested;

    this.currentQuestion = null;
    this.selectedOption = null;
    this.feedback = null;
  }

  setQuestion(q) {
    this.currentQuestion = q;
    this.selectedOption = null;
    this.feedback = null;
    this.render();
  }

  setFeedback(feedbackObj) {
    this.feedback = feedbackObj;
    this.render();
  }

  render() {
    if (!this.container) return;

    if (!this.currentQuestion) {
      this.container.innerHTML = `
        <div class="question-card">
          <p class="question-text">Loading awesome standard questions...</p>
        </div>
      `;
      return;
    }

    const q = this.currentQuestion;
    const qText = q.text || q.question || '';
    const choices = q.choices || q.options || [];
    const gradeTag = q.grade ? `Grade ${q.grade}` : (q.gradeBand || q.grade_band || 'k-12');
    const stdTag = q.standard ? ` • ${q.standard}` : '';

    const optionsHTML = choices.map((opt, idx) => {
      const isSelected = this.selectedOption === opt;
      return `
        <button class="option-btn ${isSelected ? 'selected' : ''}" data-option="${opt}">
          <span>${String.fromCharCode(65 + idx)}. ${opt}</span>
          ${isSelected ? '<span>✓</span>' : ''}
        </button>
      `;
    }).join('');

    let feedbackHTML = '';
    if (this.feedback) {
      const boxClass = this.feedback.isCorrect ? 'correct' : 'incorrect';
      feedbackHTML = `
        <div class="feedback-box ${boxClass}">
          ${this.feedback.feedback}
          ${this.feedback.hint ? `<br><strong>Hint:</strong> ${this.feedback.hint}` : ''}
        </div>
      `;
    }

    this.container.innerHTML = `
      <div class="question-card">
        <div class="question-header">
          <span class="subject-chip">${q.subject || 'Math'} • ${gradeTag}${stdTag}</span>
          <button class="q-voice-btn" id="btn-read-aloud">
            🔊 Listen
          </button>
        </div>
        <p class="question-text">${qText}</p>
        ${choices.length > 0 ? `<div class="options-grid" id="options-grid">${optionsHTML}</div>` : ''}
        ${feedbackHTML}
        <div class="q-actions">
          <button class="action-button primary" id="btn-submit-answer">
            ${localizationEngine.t('submitAnswer', {}, 'Submit Answer')}
          </button>
          <button class="action-button secondary" id="btn-ask-hint">
            ${localizationEngine.t('askHint', {}, 'Ask for Hint 💡')}
          </button>
        </div>
      </div>
    `;

    this._bindEvents();
  }

  _bindEvents() {
    const grid = document.getElementById('options-grid');
    if (grid) {
      grid.addEventListener('click', (e) => {
        const btn = e.target.closest('.option-btn');
        if (btn) {
          audioEngine.playPop();
          this.selectedOption = btn.getAttribute('data-option');
          this.render();
        }
      });
    }

    const readBtn = document.getElementById('btn-read-aloud');
    if (readBtn) {
      readBtn.addEventListener('click', () => {
        audioEngine.playPop();
        if (this.currentQuestion) {
          const qText = this.currentQuestion.text || this.currentQuestion.question;
          voiceController.speak(qText);
        }
      });
    }

    const submitBtn = document.getElementById('btn-submit-answer');
    if (submitBtn) {
      submitBtn.addEventListener('click', () => {
        audioEngine.playPop();
        if (this.selectedOption && this.onAnswerSubmit) {
          this.onAnswerSubmit(this.currentQuestion.id, this.selectedOption);
        }
      });
    }

    const hintBtn = document.getElementById('btn-ask-hint');
    if (hintBtn) {
      hintBtn.addEventListener('click', () => {
        audioEngine.playPop();
        if (this.onHintRequested) {
          this.onHintRequested(this.currentQuestion);
        }
      });
    }
  }
}
