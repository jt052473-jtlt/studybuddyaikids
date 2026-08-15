import { curriculumService } from '../services/curriculumService.js';

export function getDirectory(req, res, next) {
  try {
    const data = curriculumService.loadDirectoryData();
    res.json({
      success: true,
      data
    });
  } catch (err) {
    next(err);
  }
}
