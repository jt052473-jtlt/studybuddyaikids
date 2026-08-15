#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 1 User Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade1.json")

new_items = [
  {
    "id": "g1-math-001",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "1.NR.1.1",
    "difficulty": 0.2,
    "text": "What is 8 + 5?",
    "choices": ["13", "12", "14", "15"],
    "answer": "13",
    "hint": "Start at 8 and count up 5 more on your fingers.",
    "explanation": "8 plus 5 equals 13."
  },
  {
    "id": "g1-math-002",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "1.NR.2.1",
    "difficulty": 0.3,
    "text": "How many tens and ones are in the number 47?",
    "choices": ["4 tens and 7 ones", "7 tens and 4 ones", "40 tens and 7 ones", "4 tens and 0 ones"],
    "answer": "4 tens and 7 ones",
    "hint": "The first digit is in the tens place, and the second digit is in the ones place.",
    "explanation": "In 47, the 4 represents 4 tens (40) and the 7 represents 7 ones."
  },
  {
    "id": "g1-math-003",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "math",
    "standard": "1.GSR.4.1",
    "difficulty": 0.2,
    "text": "How many sides does a triangle have?",
    "choices": ["3", "4", "5", "6"],
    "answer": "3",
    "hint": "Tri means three, like a tricycle with three wheels.",
    "explanation": "A triangle is a shape with exactly 3 straight sides and 3 corners."
  },
  {
    "id": "g1-sci-001",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "science",
    "standard": "S1E1.a",
    "difficulty": 0.2,
    "text": "Which season comes after winter when flowers begin to bloom?",
    "choices": ["Spring", "Summer", "Fall", "Winter"],
    "answer": "Spring",
    "hint": "The weather gets warmer, baby animals are born, and trees grow new green leaves.",
    "explanation": "Spring follows winter, bringing warmer temperatures and blooming plants."
  },
  {
    "id": "g1-sci-002",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "science",
    "standard": "S1P1.a",
    "difficulty": 0.3,
    "text": "What causes sound to be made when you strum a guitar string?",
    "choices": ["Vibrations", "Electricity", "Light waves", "Cold air"],
    "answer": "Vibrations",
    "hint": "Sound happens when something shakes or moves back and forth very quickly.",
    "explanation": "All sounds are produced by vibrations, which are rapid back-and-forth movements."
  },
  {
    "id": "g1-hist-001",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "history",
    "standard": "SS1H1.a",
    "difficulty": 0.3,
    "text": "Which famous American helped establish our country, invented bifocals, and experimented with lightning using a kite?",
    "choices": ["Benjamin Franklin", "Thomas Jefferson", "George Washington", "Abraham Lincoln"],
    "answer": "Benjamin Franklin",
    "hint": "He was a famous inventor, printer, and founding leader.",
    "explanation": "Benjamin Franklin was an inventor, scientist, and leader who helped establish the United States."
  },
  {
    "id": "g1-hist-002",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "history",
    "standard": "SS1G1.a",
    "difficulty": 0.2,
    "text": "What type of map shows bodies of water, mountains, and land features?",
    "choices": ["A physical map", "A road map", "A weather map", "A population map"],
    "answer": "A physical map",
    "hint": "It shows real physical earth features like rivers, lakes, and hills.",
    "explanation": "A physical map displays the natural landscape and terrain features of an area."
  },
  {
    "id": "g1-read-001",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "reading",
    "standard": "ELAGSE1RF3",
    "difficulty": 0.2,
    "text": "Which word has the same vowel sound as 'cat'?",
    "choices": ["Bat", "Cot", "Cut", "Car"],
    "answer": "Bat",
    "hint": "Listen for the short 'a' sound: /æ/.",
    "explanation": "'Bat' and 'cat' both share the short 'a' vowel sound and rhyme."
  },
  {
    "id": "g1-stem-001",
    "grade": 1,
    "gradeBand": "k-2",
    "subject": "stem",
    "standard": "S1CS1",
    "difficulty": 0.3,
    "text": "Which tool would you use to observe a tiny ant up close?",
    "choices": ["A magnifying glass", "A ruler", "A thermometer", "A scale"],
    "answer": "A magnifying glass",
    "hint": "This hand tool uses a curved lens to make small things look bigger.",
    "explanation": "A magnifying glass (hand lens) makes small objects appear larger for closer scientific observation."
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

    print(f"✅ Successfully merged Grade 1 items! Total items in grade1.json: {len(merged)}")

if __name__ == "__main__":
    main()
