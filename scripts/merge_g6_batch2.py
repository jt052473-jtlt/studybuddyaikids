#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 6 Batch 2 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "middle_68", "grade6.json")

new_items = [
  {
    "id": "g6-math-005",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.4.2",
    "difficulty": 0.5,
    "text": "If a car travels 180 miles in 3 hours, what is its unit rate of speed in miles per hour?",
    "choices": ["60 mph", "50 mph", "540 mph", "65 mph"],
    "answer": "60 mph",
    "hint": "Divide total miles by total hours to find the speed for 1 single hour.",
    "explanation": "180 miles ÷ 3 hours = 60 miles per hour."
  },
  {
    "id": "g6-math-006",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.PAR.6.1",
    "difficulty": 0.5,
    "text": "Which expression represents the phrase: 'five less than twice a number y'?",
    "choices": ["2y - 5", "5 - 2y", "2(y - 5)", "5y - 2"],
    "answer": "2y - 5",
    "hint": "'Twice a number y' is 2y. 'Five less than' means subtract 5 from that amount.",
    "explanation": "'Twice a number y' is 2y. Subtracting 5 gives the algebraic expression 2y - 5."
  },
  {
    "id": "g6-math-007",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.1.3",
    "difficulty": 0.5,
    "text": "What is the Greatest Common Factor (GCF) of 24 and 36?",
    "choices": ["12", "6", "4", "72"],
    "answer": "12",
    "hint": "List the factors of both numbers. What is the largest factor they have in common?",
    "explanation": "Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24. Factors of 36: 1, 2, 3, 4, 6, 9, 12, 18, 36. The greatest shared factor is 12."
  },
  {
    "id": "g6-math-008",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.4.4",
    "difficulty": 0.5,
    "text": "What is 35% written as a decimal and as a fraction in simplest form?",
    "choices": ["0.35 and 7/20", "3.5 and 35/100", "0.035 and 7/20", "0.35 and 1/3"],
    "answer": "0.35 and 7/20",
    "hint": "35% means 35 out of 100 (35/100). Divide numerator and denominator by 5 to simplify.",
    "explanation": "35% = 0.35 = 35/100. Dividing top and bottom by 5 simplifies to 7/20."
  },
  {
    "id": "g6-math-009",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.GSR.5.2",
    "difficulty": 0.6,
    "text": "What is the surface area of a cube whose edge length measures 4 cm?",
    "choices": ["96 sq cm", "64 sq cm", "24 sq cm", "16 sq cm"],
    "answer": "96 sq cm",
    "hint": "A cube has 6 identical square faces. Find the area of one face (4 × 4) and multiply by 6.",
    "explanation": "Area of one face = 4 × 4 = 16 sq cm. Surface area = 6 faces × 16 = 96 square centimeters."
  },
  {
    "id": "g6-sci-004",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E5.e",
    "difficulty": 0.5,
    "text": "What type of plate boundary is formed when two tectonic plates collide and push toward each other?",
    "choices": ["Convergent boundary", "Divergent boundary", "Transform boundary", "Rift zone"],
    "answer": "Convergent boundary",
    "hint": "These boundaries often form towering mountain ranges or deep subduction trenches.",
    "explanation": "Convergent boundaries occur where tectonic plates push together, forming mountains, trenches, and volcanic arcs."
  },
  {
    "id": "g6-sci-005",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E4.a",
    "difficulty": 0.4,
    "text": "Which layer of the atmosphere contains almost all of Earth's weather, clouds, and breathable air?",
    "choices": ["Troposphere", "Stratosphere", "Mesosphere", "Thermosphere"],
    "answer": "Troposphere",
    "hint": "It is the lowest atmospheric layer extending from the ground up to roughly 7–12 miles.",
    "explanation": "The troposphere is the lowest atmospheric layer where weather occurs and convection cycles air."
  },
  {
    "id": "g6-sci-006",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E1.a",
    "difficulty": 0.5,
    "text": "What causes the changing cycle of seasons on Earth throughout the year?",
    "choices": [
      "The 23.5-degree tilt of Earth's axis as it revolves around the Sun",
      "The changing distance between Earth and the Sun",
      "The rotation of Earth on its axis every 24 hours",
      "Solar flares from the Sun's surface"
    ],
    "answer": "The 23.5-degree tilt of Earth's axis as it revolves around the Sun",
    "hint": "Think about how Earth is tilted as it travels along its year-long orbital path.",
    "explanation": "Earth's seasons are caused by its axial tilt (23.5°), which varies the angle and duration of direct sunlight as Earth orbits the Sun."
  },
  {
    "id": "g6-hist-003",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6G4.a",
    "difficulty": 0.4,
    "text": "Which man-made waterway in Central America connects the Atlantic Ocean to the Pacific Ocean?",
    "choices": ["The Panama Canal", "The Suez Canal", "The Erie Canal", "The St. Lawrence Seaway"],
    "answer": "The Panama Canal",
    "hint": "It cuts across the narrow isthmus of Panama, eliminating the need to sail around South America.",
    "explanation": "Opened in 1914, the Panama Canal links the Atlantic and Pacific oceans for global shipping."
  },
  {
    "id": "g6-hist-004",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6CG1.a",
    "difficulty": 0.5,
    "text": "In which type of democratic government is the Prime Minister elected from the legislative branch rather than directly by citizens?",
    "choices": ["Parliamentary democracy", "Presidential democracy", "Autocracy", "Absolute monarchy"],
    "answer": "Parliamentary democracy",
    "hint": "Countries like the United Kingdom and Canada operate under this system.",
    "explanation": "In a parliamentary democracy, the executive leader (Prime Minister) is chosen by members of the legislature (parliament)."
  },
  {
    "id": "g6-read-002",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "reading",
    "standard": "ELAGSE6RL4",
    "difficulty": 0.5,
    "text": "What is the tone of a piece of writing?",
    "choices": [
      "The author's attitude toward the subject matter",
      "The dictionary definition of a word",
      "The sequence of events in the story",
      "The atmospheric feeling created for the reader"
    ],
    "answer": "The author's attitude toward the subject matter",
    "hint": "Tone reflects the writer's attitude (e.g., serious, humorous, sarcastic, encouraging).",
    "explanation": "Tone is the author's personal attitude or voice expressed through word choice and style."
  },
  {
    "id": "g6-stem-002",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "stem",
    "standard": "MS-ETS1-4",
    "difficulty": 0.6,
    "text": "In a computer system, what does the CPU (Central Processing Unit) do?",
    "choices": [
      "It executes instructions and processes data calculations",
      "It permanently stores files when the power is off",
      "It displays the visual interface on the monitor",
      "It supplies physical electric current to the motherboard"
    ],
    "answer": "It executes instructions and processes data calculations",
    "hint": "It is often called the 'brain' of the computer.",
    "explanation": "The CPU interprets and executes program instructions, performing the logical and arithmetic calculations required by software."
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

    print(f"✅ Successfully merged Grade 6 batch 2 items! Total items in grade6.json: {len(merged)}")

if __name__ == "__main__":
    main()
