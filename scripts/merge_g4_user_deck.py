#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 4 User Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade4.json")

new_items = [
  {
    "id": "g4-math-001",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "4.NR.2.1",
    "difficulty": 0.4,
    "text": "What is 346 × 7?",
    "choices": ["2,422", "2,402", "2,382", "2,452"],
    "answer": "2,422",
    "hint": "Multiply place by place: (300 × 7) + (40 × 7) + (6 × 7).",
    "explanation": "2,100 + 280 + 42 = 2,422."
  },
  {
    "id": "g4-math-002",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "4.NR.4.1",
    "difficulty": 0.4,
    "text": "Which fraction is equivalent to 3/5?",
    "choices": ["6/10", "4/10", "6/15", "5/3"],
    "answer": "6/10",
    "hint": "Multiply both numerator and denominator by 2.",
    "explanation": "(3 × 2) / (5 × 2) = 6/10."
  },
  {
    "id": "g4-math-003",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "4.NR.4.3",
    "difficulty": 0.5,
    "text": "What is 2 3/8 + 1 2/8?",
    "choices": ["3 5/8", "3 5/16", "3 1/8", "4 1/8"],
    "answer": "3 5/8",
    "hint": "Add the whole numbers (2 + 1) and then add the fraction parts (3/8 + 2/8).",
    "explanation": "2 + 1 = 3, and 3/8 + 2/8 = 5/8, giving 3 5/8."
  },
  {
    "id": "g4-math-004",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "4.GSR.8.1",
    "difficulty": 0.4,
    "text": "What type of angle measures exactly 90 degrees?",
    "choices": ["Right angle", "Acute angle", "Obtuse angle", "Straight angle"],
    "answer": "Right angle",
    "hint": "Think of the square corner of a sheet of paper or a picture frame.",
    "explanation": "A right angle measures exactly 90° and forms a perpendicular square corner."
  },
  {
    "id": "g4-math-005",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "4.MDR.6.2",
    "difficulty": 0.5,
    "text": "A rectangular rug has a length of 9 feet and a width of 5 feet. What is its perimeter?",
    "choices": ["28 feet", "45 feet", "14 feet", "36 feet"],
    "answer": "28 feet",
    "hint": "Perimeter is the distance all the way around: add (2 × length) + (2 × width).",
    "explanation": "Perimeter = 9 + 9 + 5 + 5 = 28 feet."
  },
  {
    "id": "g4-sci-001",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S4E1.a",
    "difficulty": 0.4,
    "text": "Which planet in our solar system is closest to the Sun?",
    "choices": ["Mercury", "Venus", "Mars", "Earth"],
    "answer": "Mercury",
    "hint": "It is the smallest planet and first in order from the Sun.",
    "explanation": "Mercury is the closest planet to the Sun in our solar system."
  },
  {
    "id": "g4-sci-002",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S4E2.a",
    "difficulty": 0.4,
    "text": "What causes day and night on Earth?",
    "choices": [
      "Earth's rotation on its axis every 24 hours",
      "Earth's orbit around the Sun every 365 days",
      "The Moon blocking the Sun's light",
      "The changing distance between Earth and the Sun"
    ],
    "answer": "Earth's rotation on its axis every 24 hours",
    "hint": "Think about Earth spinning around like a top.",
    "explanation": "Earth's rotation on its axis once every 24 hours creates the daily cycle of day (facing the Sun) and night (facing away)."
  },
  {
    "id": "g4-sci-003",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S4P1.a",
    "difficulty": 0.4,
    "text": "What form of energy travels in straight lines and allows us to see objects?",
    "choices": ["Light energy", "Sound energy", "Thermal energy", "Magnetic energy"],
    "answer": "Light energy",
    "hint": "It can reflect off mirrors and refract through lenses.",
    "explanation": "Light is electromagnetic radiation that travels in straight paths (rays) and enables sight."
  },
  {
    "id": "g4-sci-004",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S4L1.a",
    "difficulty": 0.5,
    "text": "In a food web, which organism makes its own food using sunlight through photosynthesis?",
    "choices": ["Producer (Green plant)", "Primary consumer (Herbivore)", "Secondary consumer (Carnivore)", "Decomposer (Fungi)"],
    "answer": "Producer (Green plant)",
    "hint": "These autotrophs produce glucose and oxygen from sunlight.",
    "explanation": "Producers (plants and algae) produce their own food energy from sunlight and form the base of ecological food chains."
  },
  {
    "id": "g4-hist-001",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS4H1.a",
    "difficulty": 0.4,
    "text": "Which British tax on paper goods, legal documents, and playing cards angered American colonists in 1765?",
    "choices": ["The Stamp Act", "The Sugar Act", "The Tea Act", "The Quartering Act"],
    "answer": "The Stamp Act",
    "hint": "Colonists rallied against it with the slogan 'No taxation without representation!'",
    "explanation": "The Stamp Act of 1765 imposed direct taxes on printed paper items in the American colonies."
  },
  {
    "id": "g4-hist-002",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS4H1.c",
    "difficulty": 0.5,
    "text": "Who was the principal author of the Declaration of Independence adopted on July 4, 1776?",
    "choices": ["Thomas Jefferson", "George Washington", "Benjamin Franklin", "John Adams"],
    "answer": "Thomas Jefferson",
    "hint": "He was a Virginia statesman who later became the third U.S. President.",
    "explanation": "Thomas Jefferson drafted the Declaration of Independence in 1776, outlining natural rights and colonial grievances."
  },
  {
    "id": "g4-hist-003",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS4H2.a",
    "difficulty": 0.5,
    "text": "What document established the supreme law of the United States and structured its three branches of government in 1787?",
    "choices": ["The U.S. Constitution", "The Articles of Confederation", "The Bill of Rights only", "The Mayflower Compact"],
    "answer": "The U.S. Constitution",
    "hint": "It begins with the famous words 'We the People...'",
    "explanation": "Written at the Philadelphia Convention in 1787, the U.S. Constitution created the framework for the federal government."
  },
  {
    "id": "g4-read-001",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "reading",
    "standard": "ELAGSE4RL1",
    "difficulty": 0.4,
    "text": "What is an explicit detail in a reading passage?",
    "choices": [
      "A fact clearly and directly stated in the text",
      "A hidden clue you have to guess",
      "The moral of the story",
      "The author's secret opinion"
    ],
    "answer": "A fact clearly and directly stated in the text",
    "hint": "Unlike an inference, you can point your finger right at the sentence in the text.",
    "explanation": "Explicit details are directly expressed and stated word-for-word in the text."
  },
  {
    "id": "g4-stem-001",
    "grade": 4,
    "gradeBand": "3-5",
    "subject": "stem",
    "standard": "S4CS2",
    "difficulty": 0.4,
    "text": "Which simple circuit component opens and closes the circuit to turn electric devices ON or OFF?",
    "choices": ["A switch", "A battery", "A copper wire", "A lightbulb filament"],
    "answer": "A switch",
    "hint": "When flipped open, it breaks the circuit loop so electricity stops flowing.",
    "explanation": "A switch controls the flow of electric current by opening (disconnecting) or closing (completing) a circuit."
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

    print(f"✅ Successfully merged Grade 4 items! Total items in grade4.json: {len(merged)}")

if __name__ == "__main__":
    main()
