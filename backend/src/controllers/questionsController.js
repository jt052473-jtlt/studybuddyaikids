import { curriculumService } from '../services/curriculumService.js';

export function getQuestions(req, res, next) {
  try {
    const { grade = 'elementary_k5', subject = 'math', lang = 'en' } = req.query;
    const questions = curriculumService.getQuestions(grade, subject, lang);
    res.json({
      success: true,
      count: questions.length,
      grade,
      subject,
      lang,
      questions
    });
  } catch (err) {
    next(err);
  }
}
