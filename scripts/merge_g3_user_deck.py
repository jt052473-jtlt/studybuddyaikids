#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 3 User Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade3.json")

new_items = [
  {
    "id": "g3-math-001",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "3.PAR.3.1",
    "difficulty": 0.3,
    "text": "What is 7 × 8?",
    "choices": ["56", "54", "48", "64"],
    "answer": "56",
    "hint": "Think: 7 × 7 is 49. Add 7 more to get 7 × 8.",
    "explanation": "7 multiplied by 8 equals 56."
  },
  {
    "id": "g3-math-002",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "3.NR.4.1",
    "difficulty": 0.4,
    "text": "Which fraction is equivalent to 1/2?",
    "choices": ["2/4", "1/3", "2/6", "3/8"],
    "answer": "2/4",
    "hint": "Multiply both the top and bottom of 1/2 by 2.",
    "explanation": "2/4 simplifies to 1/2 because 2 is half of 4."
  },
  {
    "id": "g3-math-003",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "3.GSR.7.1",
    "difficulty": 0.4,
    "text": "A rectangular garden has a length of 6 feet and a width of 4 feet. What is the area of the garden?",
    "choices": ["24 square feet", "20 square feet", "10 square feet", "12 square feet"],
    "answer": "24 square feet",
    "hint": "Area of a rectangle = length × width.",
    "explanation": "Area = 6 × 4 = 24 square feet."
  },
  {
    "id": "g3-sci-001",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S3L1.a",
    "difficulty": 0.3,
    "text": "Which geographic region in Georgia is characterized by red clay soil, rolling hills, and is home to Atlanta?",
    "choices": ["The Piedmont region", "The Coastal Plain", "The Blue Ridge Mountains", "The Barrier Islands"],
    "answer": "The Piedmont region",
    "hint": "'Piedmont' means foothills. It sits right in the middle of Georgia.",
    "explanation": "The Piedmont region features rolling hills, red clay, and holds the majority of Georgia's population."
  },
  {
    "id": "g3-sci-002",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S3P1.b",
    "difficulty": 0.4,
    "text": "What type of heat transfer occurs when heat moves directly between two objects that are touching?",
    "choices": ["Conduction", "Convection", "Radiation", "Insulation"],
    "answer": "Conduction",
    "hint": "Like touching a metal spoon left in a hot cup of soup.",
    "explanation": "Conduction is the direct transfer of thermal energy between substances that are in physical contact."
  },
  {
    "id": "g3-hist-001",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS3H1.a",
    "difficulty": 0.4,
    "text": "Which American Indian group lived in the Arctic region, built igloos for winter shelter, and hunted seals?",
    "choices": ["The Inuit", "The Hopi", "The Seminole", "The Cherokee"],
    "answer": "The Inuit",
    "hint": "They adapted to freezing arctic tundra conditions in northern Alaska and Canada.",
    "explanation": "The Inuit inhabited the harsh Arctic region, relying on marine mammals and constructing insulated snow-block shelters (igloos)."
  },
  {
    "id": "g3-hist-002",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS3H2.a",
    "difficulty": 0.4,
    "text": "Which European explorer was the first to explore the interior of Georgia looking for gold in 1540?",
    "choices": ["Hernando de Soto", "Christopher Columbus", "Henry Hudson", "John Cabot"],
    "answer": "Hernando de Soto",
    "hint": "He was a Spanish conquistador who traveled across the American Southeast.",
    "explanation": "Hernando de Soto led a Spanish expedition through Georgia in 1540 in search of riches and gold."
  },
  {
    "id": "g3-read-001",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "reading",
    "standard": "ELAGSE3RL4",
    "difficulty": 0.4,
    "text": "What does the prefix 'un-' mean in words like 'unhappy' or 'unlock'?",
    "choices": ["Not or the opposite of", "Again", "Before", "Full of"],
    "answer": "Not or the opposite of",
    "hint": "'Unhappy' means not happy; 'unlock' means the opposite of lock.",
    "explanation": "The prefix 'un-' means 'not' or reverses an action."
  },
  {
    "id": "g3-stem-001",
    "grade": 3,
    "gradeBand": "3-5",
    "subject": "stem",
    "standard": "S3CS3",
    "difficulty": 0.4,
    "text": "In a scientific experiment, what is a variable?",
    "choices": [
      "A factor that can change or be tested",
      "A rule that can never be broken",
      "The final conclusion written in a report",
      "A drawing of laboratory glassware"
    ],
    "answer": "A factor that can change or be tested",
    "hint": "Think of what you intentionally change to see if it causes a different result.",
    "explanation": "A variable is any condition, trait, or factor that can exist in differing amounts or types during an investigation."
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

    print(f"✅ Successfully merged Grade 3 items! Total items in grade3.json: {len(merged)}")

if __name__ == "__main__":
    main()
