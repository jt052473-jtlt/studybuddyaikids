import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const DATA_DIR = path.join(__dirname, '../../data');

export class CurriculumService {
  constructor() {
    this.cache = new Map();
  }

  loadDirectoryData() {
    const plushiesPath = path.join(DATA_DIR, 'plushies.json');
    const rewardsPath = path.join(DATA_DIR, 'rewards.json');
    const locDir = path.join(DATA_DIR, 'localization');

    const plushies = fs.existsSync(plushiesPath) ? JSON.parse(fs.readFileSync(plushiesPath, 'utf8')) : [];
    const rewards = fs.existsSync(rewardsPath) ? JSON.parse(fs.readFileSync(rewardsPath, 'utf8')) : {};
    
    const localizations = {};
    if (fs.existsSync(locDir)) {
      const files = fs.readdirSync(locDir);
      for (const file of files) {
        if (file.endsWith('.json')) {
          const langKey = file.replace('.json', '');
          const content = JSON.parse(fs.readFileSync(path.join(locDir, file), 'utf8'));
          localizations[langKey] = content;
        }
      }
    }

    return {
      plushies,
      rewards,
      localizations,
      gradeBands: [
        { key: 'elementary_k5', label: 'Grades K-5 (Elementary)' },
        { key: 'middle_68', label: 'Grades 6-8 (Middle School)' },
        { key: 'high_912', label: 'Grades 9-12 (High School)' },
        { key: 'gmas', label: 'GMAS Prep (Georgia Milestones)' }
      ],
      subjects: ['math', 'science', 'reading', 'history', 'stem', 'gmas'],
      grades: {
        elementary_k5: ['1', '2', '3', '4', '5'],
        middle_68: ['6', '7', '8'],
        high_912: ['9', '10', '11', '12'],
        gmas: ['3', '4', '5', '6', '7', '8', 'algebra1', 'biology', 'americanlit', 'ushistory']
      }
    };
  }

  getQuestions(grade = 'elementary_k5', subject = 'math', lang = 'en') {
    let questions = [];

    // Special GMAS routing
    if (subject === 'gmas' || grade === 'gmas' || grade.startsWith('gmas_')) {
      const gmasGrade = grade.replace('gmas_', '');
      const targetFile = ['3','4','5','6','7','8'].includes(gmasGrade) ? `grade${gmasGrade}.json` : (gmasGrade !== 'gmas' ? `${gmasGrade}.json` : 'grade5.json');
      const filePath = path.join(DATA_DIR, 'curriculum/gmas', targetFile);
      if (fs.existsSync(filePath)) {
        questions = JSON.parse(fs.readFileSync(filePath, 'utf8'));
      } else {
        // Load all GMAS files
        const gmasDir = path.join(DATA_DIR, 'curriculum/gmas');
        if (fs.existsSync(gmasDir)) {
          const files = fs.readdirSync(gmasDir);
          for (const file of files) {
            if (file.endsWith('.json')) {
              const content = JSON.parse(fs.readFileSync(path.join(gmasDir, file), 'utf8'));
              questions.push(...content);
            }
          }
        }
      }
      return questions;
    }

    const numGrade = parseInt(grade, 10);
    if (!isNaN(numGrade)) {
      const folder = numGrade <= 5 ? 'elementary_k5' : (numGrade <= 8 ? 'middle_68' : 'high_912');
      const filePath = path.join(DATA_DIR, 'curriculum', folder, `grade${numGrade}.json`);
      if (fs.existsSync(filePath)) {
        const content = JSON.parse(fs.readFileSync(filePath, 'utf8'));
        questions.push(...content);
      }
    } else {
      const curriculumPath = path.join(DATA_DIR, 'curriculum', grade);
      if (fs.existsSync(curriculumPath)) {
        const files = fs.readdirSync(curriculumPath);
        for (const file of files) {
          if (file.endsWith('.json')) {
            const content = JSON.parse(fs.readFileSync(path.join(curriculumPath, file), 'utf8'));
            questions.push(...content);
          }
        }
      }
    }

    if (subject && subject !== 'all') {
      questions = questions.filter(q => q.subject.toLowerCase() === subject.toLowerCase());
    }

    return questions;
  }
}

export const curriculumService = new CurriculumService();
