#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 2 User Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade2.json")

new_items = [
  {
    "id": "g2-math-001",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "2.NR.2.1",
    "difficulty": 0.3,
    "text": "What is 46 + 38?",
    "choices": ["84", "74", "82", "94"],
    "answer": "84",
    "hint": "Add the ones first: 6 + 8 = 14. Regroup the 1 ten to the tens column: 1 + 4 + 3 = 8.",
    "explanation": "46 + 38 = 84."
  },
  {
    "id": "g2-math-002",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "2.MDR.6.1",
    "difficulty": 0.3,
    "text": "If you have 2 quarters, 1 dime, and 3 pennies, how much money do you have in total?",
    "choices": ["63 cents", "73 cents", "53 cents", "65 cents"],
    "answer": "63 cents",
    "hint": "2 quarters = 50¢, 1 dime = 10¢, and 3 pennies = 3¢. Add 50 + 10 + 3.",
    "explanation": "50¢ + 10¢ + 3¢ = 63¢."
  },
  {
    "id": "g2-math-003",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "2.GSR.7.1",
    "difficulty": 0.3,
    "text": "How many vertices (corners) does a rectangular prism (box) have?",
    "choices": ["8", "6", "12", "4"],
    "answer": "8",
    "hint": "Count 4 corners on top and 4 corners on the bottom.",
    "explanation": "A rectangular prism has 8 vertices (corners), 6 flat faces, and 12 edges."
  },
  {
    "id": "g2-sci-001",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "science",
    "standard": "S2P1.a",
    "difficulty": 0.3,
    "text": "Which state of matter has a definite shape and a definite volume?",
    "choices": ["Solid", "Liquid", "Gas", "Steam"],
    "answer": "Solid",
    "hint": "A wooden block, an ice cube, or a pencil are examples of this state.",
    "explanation": "A solid maintains its fixed shape and volume unless broken or melted."
  },
  {
    "id": "g2-sci-002",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "science",
    "standard": "S2L1.a",
    "difficulty": 0.3,
    "text": "What is the stage in a butterfly's life cycle when it is inside a protective shell before emerging as an adult?",
    "choices": ["Chrysalis (Pupa)", "Caterpillar (Larva)", "Egg", "Tadpole"],
    "answer": "Chrysalis (Pupa)",
    "hint": "Inside this cocoon-like shell, the caterpillar transforms into a winged butterfly.",
    "explanation": "During the pupa (chrysalis) stage, the insect undergoes metamorphosis to become an adult butterfly."
  },
  {
    "id": "g2-hist-001",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "history",
    "standard": "SS2H1.a",
    "difficulty": 0.3,
    "text": "Which Cherokee leader created the Cherokee written alphabet (syllabary) in Georgia?",
    "choices": ["Sequoyah", "Tomochichi", "James Oglethorpe", "Martin Luther King Jr."],
    "answer": "Sequoyah",
    "hint": "He created 85 symbols so his people could read and write their language.",
    "explanation": "Sequoyah invented the Cherokee syllabary, enabling the Cherokee nation to read, write, and publish newspapers."
  },
  {
    "id": "g2-hist-002",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "history",
    "standard": "SS2H1.b",
    "difficulty": 0.3,
    "text": "Which Creek leader served as an important peacemaker, interpreter, and trader in early colonial Georgia?",
    "choices": ["Mary Musgrove", "Pocahontas", "Sacagawea", "Harriet Tubman"],
    "answer": "Mary Musgrove",
    "hint": "She used her bilingual skills to help James Oglethorpe communicate with Chief Tomochichi.",
    "explanation": "Mary Musgrove was a Creek interpreter and trader whose diplomacy was crucial in the founding of Georgia."
  },
  {
    "id": "g2-read-001",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "reading",
    "standard": "ELAGSE2RL3",
    "difficulty": 0.3,
    "text": "Where and when a story takes place is called the story's:",
    "choices": ["Setting", "Plot", "Theme", "Author"],
    "answer": "Setting",
    "hint": "Examples include 'a sunny afternoon in the forest' or 'outer space in the year 3000'.",
    "explanation": "The setting describes both the time period and the geographic place where narrative events occur."
  },
  {
    "id": "g2-stem-001",
    "grade": 2,
    "gradeBand": "k-2",
    "subject": "stem",
    "standard": "S2CS2",
    "difficulty": 0.3,
    "text": "Which simple machine consists of a grooved wheel with a rope used to lift heavy buckets or flags?",
    "choices": ["A pulley", "A wedge", "A lever", "An inclined plane"],
    "answer": "A pulley",
    "hint": "You pull down on one side of the rope to make the object rise up on the other.",
    "explanation": "A pulley uses a grooved wheel and cord to change the direction of force and lift heavy loads easily."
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

    print(f"✅ Successfully merged Grade 2 items! Total items in grade2.json: {len(merged)}")

if __name__ == "__main__":
    main()
