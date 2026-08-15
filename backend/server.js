import express from 'express';
import cors from 'cors';
import path from 'path';
import { fileURLToPath } from 'url';
import { getDirectory, getQuestions } from './src/controllers/curriculumController.js';
import { postEvaluate } from './src/controllers/evaluateController.js';
import { errorHandler } from './src/middleware/errorHandler.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const port = process.env.PORT || 10000;

app.use(cors());
app.use(express.json());

// Part A: static mounts so frontend resolves /src and /data
app.use(express.static(path.join(__dirname, '../frontend/public')));
app.use('/src', express.static(path.join(__dirname, '../frontend/src')));
app.use('/data', express.static(path.join(__dirname, 'data')));

// API routes
app.get('/api/directory', getDirectory);
app.get('/api/questions', getQuestions);
app.post('/api/evaluate', postEvaluate);

// Error handling
app.use(errorHandler);

app.listen(port, () => {
  console.log(`Backend running on port ${port}`);
});
