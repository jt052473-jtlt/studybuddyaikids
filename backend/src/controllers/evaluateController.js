import { evaluateService } from '../services/evaluateService.js';

export function evaluateAnswer(req, res, next) {
  try {
    const result = evaluateService.evaluateAnswer(req.body);
    res.json({
      success: true,
      ...result
    });
  } catch (err) {
    next(err);
  }
}

export const postEvaluate = evaluateAnswer;
