#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 6 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "middle_68", "grade6.json")

new_items = [
  {
    "id": "g6-math-001",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.4.1",
    "difficulty": 0.4,
    "text": "A recipe uses 3 cups of flour for every 2 cups of sugar. What is the ratio of sugar to flour?",
    "choices": ["2:3", "3:2", "2:5", "3:5"],
    "answer": "2:3",
    "hint": "Pay close attention to the order asked in the question: sugar first, then flour.",
    "explanation": "Because the question asks for the ratio of sugar (2) to flour (3), the ratio is written as 2:3."
  },
  {
    "id": "g6-math-002",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.PAR.6.2",
    "difficulty": 0.5,
    "text": "Solve for x: 3x + 7 = 22",
    "choices": ["x = 5", "x = 6", "x = 7", "x = 4"],
    "answer": "x = 5",
    "hint": "First subtract 7 from both sides, then divide by 3.",
    "explanation": "Subtract 7: 3x = 15. Divide by 3: x = 5."
  },
  {
    "id": "g6-math-003",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.NR.2.2",
    "difficulty": 0.5,
    "text": "What is the absolute value of -14, written as |-14|?",
    "choices": ["14", "-14", "0", "28"],
    "answer": "14",
    "hint": "Absolute value measures the distance from zero on a number line, which is always positive.",
    "explanation": "The distance from -14 to 0 on a number line is 14 units, so |-14| = 14."
  },
  {
    "id": "g6-math-004",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "math",
    "standard": "6.GSR.5.1",
    "difficulty": 0.5,
    "text": "What is the area of a right triangle with a base of 8 meters and a height of 6 meters?",
    "choices": ["24 sq meters", "48 sq meters", "14 sq meters", "32 sq meters"],
    "answer": "24 sq meters",
    "hint": "The formula for the area of a triangle is (base × height) ÷ 2.",
    "explanation": "Area = (1/2) × base × height = (1/2) × 8 × 6 = 24 square meters."
  },
  {
    "id": "g6-sci-001",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E5.f",
    "difficulty": 0.4,
    "text": "Which layer of the Earth is located directly beneath the crust and makes up the thickest layer of solid rock?",
    "choices": ["Mantle", "Outer core", "Inner core", "Lithosphere"],
    "answer": "Mantle",
    "hint": "It sits between the Earth's crust and the liquid outer core.",
    "explanation": "The mantle is the thick middle layer of Earth, composed of dense, hot rock beneath the outer crust."
  },
  {
    "id": "g6-sci-002",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E5.a",
    "difficulty": 0.5,
    "text": "What type of rock is formed from the cooling and solidification of molten magma or lava?",
    "choices": ["Igneous rock", "Sedimentary rock", "Metamorphic rock", "Fossilized rock"],
    "answer": "Igneous rock",
    "hint": "Basalt, granite, and obsidian belong to this heat-born category.",
    "explanation": "Igneous rocks form when molten rock (magma beneath the surface or lava on the surface) cools and hardens."
  },
  {
    "id": "g6-sci-003",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "science",
    "standard": "S6E3.b",
    "difficulty": 0.5,
    "text": "What ocean feature causes deep water ocean currents by differences in water temperature and salinity (saltiness)?",
    "choices": ["Thermohaline circulation", "Surface wind currents", "Tsunami waves", "Spring tides"],
    "answer": "Thermohaline circulation",
    "hint": "'Thermo' refers to heat, and 'haline' refers to salt content.",
    "explanation": "Thermohaline circulation drives deep ocean conveyor currents through density differences caused by temperature and salinity."
  },
  {
    "id": "g6-hist-001",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6G8.a",
    "difficulty": 0.4,
    "text": "Which major mountain range separates the European continent from the Asian continent in Russia?",
    "choices": ["The Ural Mountains", "The Alps", "The Pyrenees", "The Himalayas"],
    "answer": "The Ural Mountains",
    "hint": "They run north-to-south through western Russia.",
    "explanation": "The Ural Mountains form the traditional physical boundary between Europe and Asia."
  },
  {
    "id": "g6-hist-002",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "history",
    "standard": "SS6H1.a",
    "difficulty": 0.5,
    "text": "Which 1919 treaty officially ended World War I and imposed heavy reparations on Germany?",
    "choices": ["Treaty of Versailles", "Treaty of Paris", "North Atlantic Treaty", "Geneva Convention"],
    "answer": "Treaty of Versailles",
    "hint": "It was signed in the Hall of Mirrors at a famous palace in France.",
    "explanation": "The Treaty of Versailles, signed in June 1919, officially concluded World War I."
  },
  {
    "id": "g6-read-001",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "reading",
    "standard": "ELAGSE6RI2",
    "difficulty": 0.5,
    "text": "What is an author's central argument or primary focus in an informational text called?",
    "choices": ["Central idea", "Theme", "Climax", "Protagonist"],
    "answer": "Central idea",
    "hint": "In fiction we call it the theme, but in non-fiction articles we look for this main point.",
    "explanation": "The central idea is the chief point an author wants to communicate about a topic in an informational text."
  },
  {
    "id": "g6-stem-001",
    "grade": 6,
    "gradeBand": "6-8",
    "subject": "stem",
    "standard": "MS-ETS1-2",
    "difficulty": 0.5,
    "text": "When building a suspension bridge, what force pulls and stretches the main steel cables?",
    "choices": ["Tension", "Compression", "Shear", "Torsion"],
    "answer": "Tension",
    "hint": "It is the pulling or stretching force acting along the length of a cable or rope.",
    "explanation": "Tension is the pulling force transmitted through cables, strings, or beams when pulled tight by forces acting from opposite ends."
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

    print(f"✅ Successfully merged Grade 6 items! Total items in grade6.json: {len(merged)}")

if __name__ == "__main__":
    main()
