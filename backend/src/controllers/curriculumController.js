import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

export const getDirectory = (req, res) => {
  res.json({
    success: true,
    data: {
      grades: ['elementary_k5', 'middle_68', 'high_912'],
      subjects: ['math', 'science', 'reading', 'history', 'stem'],
      languages: ['en', 'es', 'ar', 'fr', 'sw'],
      plushies: [
        { id: 'barnaby', name: 'Barnaby Bear', voicePitch: 1.0, greeting: 'Hello learning pal!' }
      ]
    }
  });
};

export const getQuestions = (req, res) => {
  const { grade, subject } = req.query;
  let folder = 'elementary_k5';
  let fileName = 'grade5.json';

  if (grade) {
    if (grade.includes('elementary') || grade === 'k-5') folder = 'elementary_k5';
    else if (grade.includes('middle') || grade === '6-8') folder = 'middle_68';
    else if (grade.includes('high') || grade === '9-12') folder = 'high_912';
    else {
      const num = parseInt(grade, 10);
      if (!isNaN(num)) {
        folder = num <= 5 ? 'elementary_k5' : (num <= 8 ? 'middle_68' : 'high_912');
        fileName = `grade${num}.json`;
      }
    }
  }

  const filePath = path.join(__dirname, '../../data/curriculum', folder, fileName);
  try {
    const data = JSON.parse(fs.readFileSync(filePath, 'utf8'));
    const filtered = subject ? data.filter(q => q.subject.toLowerCase() === subject.toLowerCase()) : data;
    res.json(filtered);
  } catch (err) {
    res.status(500).json({ error: `Failed to load curriculum file: ${fileName}` });
  }
};
