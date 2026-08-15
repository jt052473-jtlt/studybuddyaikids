#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 6 Batch 3 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "middle_68", "grade6.json")

new_items = [
  {
    "id": "g6-math-010",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.2.1",
    "difficulty": 0.5,
    "text": "What is -8 + 15?",
    "choices": ["7", "-7", "23", "-23"],
    "answer": "7",
    "hint": "Start at -8 on a number line and move 15 units to the right.",
    "explanation": "15 - 8 = 7, with the positive sign because 15 has the greater absolute value."
  },
  {
    "id": "g6-math-011",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.PAR.7.1",
    "difficulty": 0.5,
    "text": "Which inequality represents the statement: 'You must be at least 48 inches tall to ride the rollercoaster'?",
    "choices": ["h ≥ 48", "h > 48", "h ≤ 48", "h < 48"],
    "answer": "h ≥ 48",
    "hint": "'At least' means 48 inches or greater (greater than or equal to).",
    "explanation": "'At least 48' includes 48 and all numbers above it, written as h ≥ 48."
  },
  {
    "id": "g6-math-012",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.1.1",
    "difficulty": 0.6,
    "text": "Evaluate: 2³ + 4 × 5",
    "choices": ["28", "60", "36", "48"],
    "answer": "28",
    "hint": "Follow order of operations: calculate exponents first (2³ = 8), then multiply (4 × 5 = 20), then add.",
    "explanation": "2³ = 8. Then 4 × 5 = 20. Finally, 8 + 20 = 28."
  },
  {
    "id": "g6-math-013",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.MDR.6.1",
    "difficulty": 0.5,
    "text": "Find the median of this data set: 12, 15, 18, 22, 25, 30, 31.",
    "choices": ["22", "18", "25", "21"],
    "answer": "22",
    "hint": "The numbers are already ordered from least to greatest; locate the exact middle value.",
    "explanation": "In an ordered list of 7 numbers, the 4th number (22) is the exact median."
  },
  {
    "id": "g6-math-014",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.3.1",
    "difficulty": 0.5,
    "text": "Solve: 3/4 ÷ 2/5",
    "choices": ["15/8", "6/20", "8/15", "5/8"],
    "answer": "15/8",
    "hint": "Multiply by the reciprocal: 3/4 × 5/2.",
    "explanation": "(3/4) × (5/2) = (3 × 5) / (4 × 2) = 15/8 (or 1 7/8)."
  },
  {
    "id": "g6-sci-007",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E2.b",
    "difficulty": 0.5,
    "text": "During which moon phase does a solar eclipse occur when the Moon passes directly between the Earth and Sun?",
    "choices": ["New Moon", "Full Moon", "First Quarter", "Waxing Gibbous"],
    "answer": "New Moon",
    "hint": "The sunlit side of the Moon faces away from Earth during this phase.",
    "explanation": "A solar eclipse can only happen during a New Moon phase when the Moon casts its shadow onto Earth."
  },
  {
    "id": "g6-sci-008",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E5.h",
    "difficulty": 0.4,
    "text": "Which property measures a mineral's resistance to being scratched, tested using Mohs Scale?",
    "choices": ["Hardness", "Cleavage", "Luster", "Streak"],
    "answer": "Hardness",
    "hint": "Diamond ranks highest at 10, while talc ranks lowest at 1.",
    "explanation": "Hardness is a mineral's scratch resistance, measured on Mohs Hardness Scale from 1 (talc) to 10 (diamond)."
  },
  {
    "id": "g6-sci-009",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E4.b",
    "difficulty": 0.5,
    "text": "What greenhouse gas is most commonly released into the atmosphere from the burning of fossil fuels?",
    "choices": ["Carbon dioxide", "Oxygen", "Argon", "Helium"],
    "answer": "Carbon dioxide",
    "hint": "Its chemical formula is CO₂ and it traps heat radiating from Earth's surface.",
    "explanation": "Carbon dioxide (CO₂) is released during the combustion of coal, oil, and gas, acting as a major heat-trapping greenhouse gas."
  },
  {
    "id": "g6-hist-005",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6E1.a",
    "difficulty": 0.5,
    "text": "Which type of economic system relies primarily on supply and demand, private property, and business competition?",
    "choices": ["Market economy", "Command economy", "Traditional economy", "Feudal economy"],
    "answer": "Market economy",
    "hint": "Prices and production are determined by free individual choices rather than government quotas.",
    "explanation": "In a market economy, private individuals and businesses own resources and make production decisions based on consumer demand."
  },
  {
    "id": "g6-hist-006",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6G1.a",
    "difficulty": 0.4,
    "text": "Which major rainforest in South America produces large amounts of global oxygen and houses vast biodiversity?",
    "choices": ["The Amazon Rainforest", "The Congo Rainforest", "The Daintree Rainforest", "The Taiga Forest"],
    "answer": "The Amazon Rainforest",
    "hint": "It spans across Brazil, Peru, and Colombia along the Amazon River basin.",
    "explanation": "The Amazon Rainforest is the largest tropical rainforest in the world, spanning millions of square kilometers in South America."
  },
  {
    "id": "g6-read-003",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "reading",
    "standard": "ELAGSE6RL1",
    "difficulty": 0.5,
    "text": "What is drawing a logical conclusion based on textual evidence and background knowledge called?",
    "choices": ["Making an inference", "Writing a summary", "Paraphrasing", "Identifying the rhyme scheme"],
    "answer": "Making an inference",
    "hint": "Reading between the lines using clues provided in the text.",
    "explanation": "An inference is a reasoned deduction formed by combining facts in the text with prior knowledge."
  },
  {
    "id": "g6-stem-003",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "stem",
    "standard": "MS-ETS1-3",
    "difficulty": 0.5,
    "text": "In engineering design, what are factors that limit or restrict a project (such as budget, time, or materials) called?",
    "choices": ["Constraints", "Criteria", "Variables", "Hypotheses"],
    "answer": "Constraints",
    "hint": "Criteria are the goals you want to achieve, while these limits hold back what is possible.",
    "explanation": "Constraints are real-world restrictions and limitations (e.g., funding limits, safety regulations, weight caps) placed on an engineering design."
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

    print(f"✅ Successfully merged Grade 6 batch 3 items! Total items in grade6.json: {len(merged)}")

if __name__ == "__main__":
    main()
