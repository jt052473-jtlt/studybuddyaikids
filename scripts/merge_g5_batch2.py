#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 5 Batch 2 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5.json")

new_items = [
  {
    "id": "g5-math-006",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.1.2",
    "difficulty": 0.4,
    "text": "What is the standard form of the number: (3 × 10) + (4 × 1) + (5 × 1/10) + (9 × 1/1000)?",
    "choices": ["34.509", "34.59", "34.059", "340.59"],
    "answer": "34.509",
    "hint": "Check the place values carefully: 5 is in the tenths place, there are 0 hundredths, and 9 is in the thousandths place.",
    "explanation": "30 + 4 + 0.5 + 0.009 = 34.509."
  },
  {
    "id": "g5-math-007",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.3.3",
    "difficulty": 0.5,
    "text": "What is 2/3 × 4/5 in simplest form?",
    "choices": ["8/15", "6/15", "8/8", "6/8"],
    "answer": "8/15",
    "hint": "Multiply the numerators together, then multiply the denominators together.",
    "explanation": "Multiply numerators: 2 × 4 = 8. Multiply denominators: 3 × 5 = 15. The fraction 8/15 cannot be simplified further."
  },
  {
    "id": "g5-math-008",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.3.5",
    "difficulty": 0.6,
    "text": "Solve: 4 ÷ 1/3",
    "choices": ["12", "4/3", "1/12", "3/4"],
    "answer": "12",
    "hint": "Dividing by a fraction is the same as multiplying by its reciprocal (flip 1/3 to 3/1).",
    "explanation": "4 ÷ (1/3) = 4 × (3/1) = 12."
  },
  {
    "id": "g5-math-009",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.GSR.8.2",
    "difficulty": 0.5,
    "text": "On a coordinate plane, what are the coordinates of the origin?",
    "choices": ["(0, 0)", "(1, 1)", "(0, 1)", "(1, 0)"],
    "answer": "(0, 0)",
    "hint": "It is the starting point where the horizontal x-axis and vertical y-axis intersect.",
    "explanation": "The origin is the center reference point on a coordinate grid located at (0, 0)."
  },
  {
    "id": "g5-math-010",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.2.2",
    "difficulty": 0.5,
    "text": "What is 12.6 ÷ 3?",
    "choices": ["4.2", "4.02", "0.42", "42"],
    "answer": "4.2",
    "hint": "Divide 126 by 3 to get 42, then place the single decimal place back in the quotient.",
    "explanation": "12.6 ÷ 3 = 4.2 because 3 × 4.2 = 12.6."
  },
  {
    "id": "g5-sci-005",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5E1.b",
    "difficulty": 0.4,
    "text": "Which destructive geological force occurs when tectonic plates suddenly slip past one another along a fault?",
    "choices": ["Earthquake", "Volcanic island formation", "Delta deposition", "Glacial movement"],
    "answer": "Earthquake",
    "hint": "This sudden release of energy causes seismic shockwaves that shake the ground.",
    "explanation": "Earthquakes are destructive forces caused by the sudden shifting and slipping of crustal plates along fault lines."
  },
  {
    "id": "g5-sci-006",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5P2.a",
    "difficulty": 0.5,
    "text": "If you freeze 100 grams of liquid water into a block of solid ice, what will the mass of the ice be?",
    "choices": ["100 grams", "110 grams", "90 grams", "50 grams"],
    "answer": "100 grams",
    "hint": "The Law of Conservation of Matter states that mass is neither created nor destroyed during a phase change.",
    "explanation": "Freezing is a physical change. While water expands in volume when frozen, its total mass remains exactly 100 grams."
  },
  {
    "id": "g5-sci-007",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5L2.a",
    "difficulty": 0.4,
    "text": "Which of the following is an inherited trait in humans rather than an acquired behavior?",
    "choices": ["Natural eye color", "Speaking Spanish", "Riding a bicycle", "Playing the piano"],
    "answer": "Natural eye color",
    "hint": "Look for a biological feature passed down genetically from parents at birth.",
    "explanation": "Eye color is determined by genetics inherited from parents, whereas languages, cycling, and musical instruments are learned behaviors."
  },
  {
    "id": "g5-sci-008",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5L3.a",
    "difficulty": 0.5,
    "text": "Which microscopic organism can be beneficial by helping make foods like bread and yogurt, but other types can cause illness?",
    "choices": ["Bacteria", "Insects", "Ferns", "Crustaceans"],
    "answer": "Bacteria",
    "hint": "These single-celled microorganisms are used in fermentation and human digestion.",
    "explanation": "Bacteria are microscopic organisms. Many are beneficial (e.g., in yogurt, soil, and gut health), while pathogenic strains cause infections."
  },
  {
    "id": "g5-hist-003",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H3.a",
    "difficulty": 0.5,
    "text": "What was the primary port of entry on the East Coast where millions of European immigrants were processed between 1892 and 1954?",
    "choices": ["Ellis Island", "Angel Island", "Plymouth Rock", "Jamestown"],
    "answer": "Ellis Island",
    "hint": "It is located in New York Harbor right near the Statue of Liberty.",
    "explanation": "Ellis Island in New York Harbor served as America's busiest immigration inspection station for European arrivals."
  },
  {
    "id": "g5-hist-004",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H4.a",
    "difficulty": 0.5,
    "text": "What major event in October 1929 signaled the start of the Great Depression across the United States?",
    "choices": ["The Stock Market Crash", "The attack on Pearl Harbor", "The signing of the Treaty of Versailles", "The Dust Bowl drought"],
    "answer": "The Stock Market Crash",
    "hint": "Often called 'Black Tuesday', stock prices suddenly plummeted on Wall Street.",
    "explanation": "The Stock Market Crash of October 1929 wiped out billions of dollars in investments, triggering the Great Depression."
  },
  {
    "id": "g5-read-002",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "reading",
    "standard": "ELAGSE5RL2",
    "difficulty": 0.5,
    "text": "What is the underlying life lesson or moral message in a fictional story called?",
    "choices": ["Theme", "Setting", "Plot", "Conflict"],
    "answer": "Theme",
    "hint": "Examples include 'honesty is the best policy' or 'courage overcomes fear'.",
    "explanation": "The theme is the central message, moral, or lesson about life that an author conveys through a narrative."
  },
  {
    "id": "g5-stem-002",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "stem",
    "standard": "S5CS3",
    "difficulty": 0.5,
    "text": "In the engineering design process, what is an initial working model built to test a concept called?",
    "choices": ["A prototype", "A blueprint", "A constraint", "A hypothesis"],
    "answer": "A prototype",
    "hint": "Engineers build this sample product to test functionality and find flaws before mass production.",
    "explanation": "A prototype is an early sample or physical model created to test and refine a design concept."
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

    print(f"✅ Successfully merged Grade 5 batch 2 items! Total items in grade5.json: {len(merged)}")

if __name__ == "__main__":
    main()
