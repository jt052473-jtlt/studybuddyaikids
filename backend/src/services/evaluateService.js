import { curriculumService } from './curriculumService.js';
import { rewardService } from './rewardService.js';

export class EvaluateService {
  evaluateAnswer(payload) {
    const { questionId, selectedAnswer, gradeBand = 'elementary_k5', currentStreak = 0 } = payload;
    
    const questions = curriculumService.getQuestions(gradeBand, 'all');
    const question = questions.find(q => q.id === questionId);

    if (!question) {
      return {
        isCorrect: false,
        feedback: "Question not found. Let's try another one!",
        hint: null,
        starsEarned: 0,
        newStreak: 0,
        mysteryBox: null
      };
    }

    const isCorrect = String(selectedAnswer).trim().toLowerCase() === String(question.answer).trim().toLowerCase();

    if (isCorrect) {
      const newStreak = currentStreak + 1;
      const starsEarned = 10 + (newStreak >= 3 ? 5 : 0);
      const dialogue = rewardService.getPraiseDialogue(question.gradeBand || question.grade_band || 'k-2');
      
      let mysteryBox = null;
      if (newStreak % 3 === 0 || Math.random() < 0.3) {
        mysteryBox = rewardService.rollMysteryBox();
      }

      return {
        isCorrect: true,
        feedback: `${dialogue} ${question.explanation}`,
        hint: null,
        starsEarned,
        newStreak,
        mysteryBox
      };
    } else {
      return {
        isCorrect: false,
        feedback: "Almost there! Let's examine the question hint and try again.",
        hint: question.hint || "Take another close look at the options!",
        starsEarned: 0,
        newStreak: 0,
        mysteryBox: null
      };
    }
  }
}

export const evaluateService = new EvaluateService();
