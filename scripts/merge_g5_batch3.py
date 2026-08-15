#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 5 Batch 3 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5.json")

new_items = [
  {
    "id": "g5-math-011",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.1.1",
    "difficulty": 0.4,
    "text": "Which comparison statement is true?",
    "choices": ["0.405 < 0.45", "0.45 < 0.405", "0.405 = 0.45", "0.045 > 0.45"],
    "answer": "0.405 < 0.45",
    "hint": "Line up the decimal points and compare the tenths, hundredths, and thousandths columns.",
    "explanation": "Comparing the hundredths place, 0 is less than 5, so 0.405 is less than 0.45."
  },
  {
    "id": "g5-math-012",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.3.2",
    "difficulty": 0.5,
    "text": "Solve: 5/6 - 1/3",
    "choices": ["1/2", "4/3", "4/6", "2/3"],
    "answer": "1/2",
    "hint": "Convert 1/3 to sixths (2/6), then subtract 5/6 - 2/6 and simplify.",
    "explanation": "5/6 - 2/6 = 3/6. Simplifying 3/6 by dividing numerator and denominator by 3 gives 1/2."
  },
  {
    "id": "g5-math-013",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.GSR.8.3",
    "difficulty": 0.5,
    "text": "Starting at the origin (0, 0), if you move 4 units right and 7 units up, what is your coordinate location?",
    "choices": ["(4, 7)", "(7, 4)", "(4, 0)", "(0, 7)"],
    "answer": "(4, 7)",
    "hint": "Coordinates are always written as (x, y), where x is horizontal (right) and y is vertical (up).",
    "explanation": "The x-coordinate is 4 (horizontal movement) and the y-coordinate is 7 (vertical movement), making the ordered pair (4, 7)."
  },
  {
    "id": "g5-math-014",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.PAR.6.2",
    "difficulty": 0.6,
    "text": "Which expression represents: 'Add 6 and 9, then multiply by 3'?",
    "choices": ["(6 + 9) × 3", "6 + (9 × 3)", "6 × 9 + 3", "6 + 9 × 3"],
    "answer": "(6 + 9) × 3",
    "hint": "Parentheses ensure addition happens first before multiplying.",
    "explanation": "Putting (6 + 9) inside parentheses ensures they are added together first before multiplying the sum by 3."
  },
  {
    "id": "g5-math-015",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.MDR.7.2",
    "difficulty": 0.5,
    "text": "How many meters are in 3.5 kilometers?",
    "choices": ["3,500 meters", "350 meters", "35,000 meters", "0.035 meters"],
    "answer": "3,500 meters",
    "hint": "There are 1,000 meters in 1 kilometer. Multiply 3.5 by 1,000.",
    "explanation": "3.5 × 1,000 = 3,500 meters."
  },
  {
    "id": "g5-sci-009",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5E1.c",
    "difficulty": 0.4,
    "text": "Which human intervention helps reduce coastal beach erosion caused by ocean waves?",
    "choices": ["Building sea walls and planting beach grass", "Paving asphalt roads along the shoreline", "Removing coastal sand dunes", "Building large harbors"],
    "answer": "Building sea walls and planting beach grass",
    "hint": "Plant roots anchor sand, while hard barriers block forceful wave impact.",
    "explanation": "Sea walls absorb wave energy and plant roots hold sand in place, protecting shorelines from rapid erosion."
  },
  {
    "id": "g5-sci-010",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5P3.b",
    "difficulty": 0.5,
    "text": "What happens when you wrap an insulated copper wire around an iron nail and connect it to a battery?",
    "choices": ["You create an electromagnet", "The nail permanently melts", "Electricity turns into sound energy only", "The circuit becomes completely non-conductive"],
    "answer": "You create an electromagnet",
    "hint": "An electric current flowing through a coiled wire creates a temporary magnetic field.",
    "explanation": "Flowing electric current creates a magnetic field around the iron core, producing a controllable temporary electromagnet."
  },
  {
    "id": "g5-sci-011",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5L1.b",
    "difficulty": 0.4,
    "text": "Which of the following plants reproduces using spores rather than seeds?",
    "choices": ["Ferns", "Oak trees", "Rose bushes", "Apple trees"],
    "answer": "Ferns",
    "hint": "Look for a non-flowering, seedless vascular plant commonly found in moist forest understories.",
    "explanation": "Ferns and mosses are non-flowering plants that reproduce via microscopic single-celled spores rather than seeds."
  },
  {
    "id": "g5-sci-012",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5L4.a",
    "difficulty": 0.5,
    "text": "Which organelle acts as the control center of a plant or animal cell, containing its DNA?",
    "choices": ["Nucleus", "Cell membrane", "Cytoplasm", "Chloroplast"],
    "answer": "Nucleus",
    "hint": "It directs cell activities much like a computer processor or central brain.",
    "explanation": "The nucleus houses the genetic material (DNA) and directs all cellular growth and reproduction activities."
  },
  {
    "id": "g5-hist-005",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H4.b",
    "difficulty": 0.5,
    "text": "What major cultural and artistic movement in the 1920s celebrated African American music, literature, and art in New York City?",
    "choices": ["The Harlem Renaissance", "The Industrial Revolution", "The Gilded Age", "The Transcendentalist Movement"],
    "answer": "The Harlem Renaissance",
    "hint": "Jazz legends like Duke Ellington and poets like Langston Hughes flourished during this era.",
    "explanation": "The Harlem Renaissance was an intellectual, social, and artistic explosion centered in Harlem, Manhattan during the 1920s."
  },
  {
    "id": "g5-hist-006",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H6.a",
    "difficulty": 0.5,
    "text": "Which landmark 1954 Supreme Court ruling declared racial segregation in public schools unconstitutional?",
    "choices": ["Brown v. Board of Education", "Plessy v. Ferguson", "Marbury v. Madison", "Dred Scott v. Sandford"],
    "answer": "Brown v. Board of Education",
    "hint": "It ruled that 'separate educational facilities are inherently unequal.'",
    "explanation": "Brown v. Board of Education (1954) outlawed state-mandated racial segregation in public educational institutions."
  },
  {
    "id": "g5-read-003",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "reading",
    "standard": "ELAGSE5RI5",
    "difficulty": 0.5,
    "text": "If an article explains why bee populations are declining and what happens to fruit crops as a result, which text structure is it using?",
    "choices": ["Cause and effect", "Chronological order", "Problem and solution only", "Compare and contrast"],
    "answer": "Cause and effect",
    "hint": "One event (cause) leads directly to another event or outcome (effect).",
    "explanation": "Cause and effect text structure analyzes reasons why things happen and the corresponding outcomes."
  },
  {
    "id": "g5-stem-003",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "stem",
    "standard": "S5CS2",
    "difficulty": 0.5,
    "text": "In computational coding, what structure repeats a block of code until a specific condition is met?",
    "choices": ["A loop", "A variable", "A comment", "A string"],
    "answer": "A loop",
    "hint": "Think of repeating actions like 'repeat 5 times' or 'while true'.",
    "explanation": "A loop repeats an execution block continuously or until a defined termination condition is reached."
  }
]

def main():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        existing = json.load(f)

    existing_ids = {item["id"] for item in existing}
    merged = list(existing)

    for item in new_items:
        if item["id"] not in existing_ids:
            merged.append(item)

    for idx, q in enumerate(merged):
        assert len(q["choices"]) == 4, f"Item #{idx} choices len != 4"
        assert q["answer"] in q["choices"], f"Item #{idx} answer '{q['answer']}' not in choices"

    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(merged, f, indent=2, ensure_ascii=False)

    print(f"✅ Successfully merged Grade 5 batch 3 items! Total items in grade5.json: {len(merged)}")

if __name__ == "__main__":
    main()
