#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Merge Grade 5 Questions Deck
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5.json")

new_items = [
  {
    "id": "g5-math-001",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.1.1",
    "difficulty": 0.4,
    "text": "What is the value of the digit 7 in the number 45.72?",
    "choices": ["7 tens", "7 tenths", "7 hundredths", "7 ones"],
    "answer": "7 tenths",
    "hint": "Look at the first place value directly to the right of the decimal point.",
    "explanation": "The first position to the right of the decimal point is the tenths place, so 7 represents 7 tenths (0.7)."
  },
  {
    "id": "g5-math-002",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.3.1",
    "difficulty": 0.5,
    "text": "What is 3/4 + 1/8?",
    "choices": ["4/12", "7/8", "5/8", "4/8"],
    "answer": "7/8",
    "hint": "Find a common denominator first. 3/4 is equal to how many eighths?",
    "explanation": "Convert 3/4 to 6/8 by multiplying top and bottom by 2. Then add 6/8 + 1/8 = 7/8."
  },
  {
    "id": "g5-math-003",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.GSR.8.1",
    "difficulty": 0.5,
    "text": "A rectangular prism has a length of 5 cm, width of 3 cm, and height of 4 cm. What is its volume?",
    "choices": ["60 cubic cm", "12 cubic cm", "20 cubic cm", "48 cubic cm"],
    "answer": "60 cubic cm",
    "hint": "Multiply length times width times height to find volume.",
    "explanation": "Volume = length × width × height = 5 × 3 × 4 = 60 cubic centimeters."
  },
  {
    "id": "g5-math-004",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.PAR.6.1",
    "difficulty": 0.6,
    "text": "Evaluate the expression: (8 + 4) × (10 - 6)",
    "choices": ["48", "36", "72", "24"],
    "answer": "48",
    "hint": "Follow PEMDAS: solve inside both sets of parentheses first, then multiply.",
    "explanation": "Inside the parentheses: (8 + 4) = 12 and (10 - 6) = 4. Then multiply 12 × 4 = 48."
  },
  {
    "id": "g5-math-005",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "math",
    "standard": "5.NR.2.1",
    "difficulty": 0.6,
    "text": "What is 4.5 × 100?",
    "choices": ["45", "450", "4,500", "0.45"],
    "answer": "450",
    "hint": "Multiplying by 100 moves the decimal point two places to the right.",
    "explanation": "Moving the decimal point two places to the right in 4.5 gives 450."
  },
  {
    "id": "g5-sci-001",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5E1.a",
    "difficulty": 0.4,
    "text": "Which landform is created by constructive forces when sediment is deposited at the mouth of a river?",
    "choices": ["Canyon", "Delta", "Sand dune", "Fault line"],
    "answer": "Delta",
    "hint": "Think of the triangle-shaped wetland that forms where a river meets an ocean or lake.",
    "explanation": "A river delta is a constructive landform created by the deposition of sediment where water flows into a larger body."
  },
  {
    "id": "g5-sci-002",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5P1.b",
    "difficulty": 0.5,
    "text": "Which of the following is an example of a chemical change?",
    "choices": ["Melting an ice cube", "Tearing a piece of paper", "A rusty bicycle chain", "Dissolving sugar in water"],
    "answer": "A rusty bicycle chain",
    "hint": "Look for a reaction that creates an entirely new substance.",
    "explanation": "Rusting occurs when iron reacts with oxygen and moisture to form iron oxide, creating a new substance via chemical change."
  },
  {
    "id": "g5-sci-003",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5L1.a",
    "difficulty": 0.4,
    "text": "Which group of animals are vertebrates that have fur, nurse their young, and are warm-blooded?",
    "choices": ["Reptiles", "Amphibians", "Mammals", "Birds"],
    "answer": "Mammals",
    "hint": "Tigers, pandas, and dolphins belong to this group.",
    "explanation": "Mammals are vertebrate animals characterized by fur or hair, warm-blooded bodies, and nursing their young."
  },
  {
    "id": "g5-sci-004",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "science",
    "standard": "S5P3.a",
    "difficulty": 0.5,
    "text": "What type of circuit has only one continuous path for electricity to flow?",
    "choices": ["Series circuit", "Parallel circuit", "Open circuit", "Short circuit"],
    "answer": "Series circuit",
    "hint": "If one bulb goes out in this single-loop circuit, all bulbs go out.",
    "explanation": "A series circuit connects all components in a single loop, providing only one path for electrical current."
  },
  {
    "id": "g5-hist-001",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H1.a",
    "difficulty": 0.4,
    "text": "Where did the Civil War begin when Confederate forces opened fire in April 1861?",
    "choices": ["Fort Sumter", "Gettysburg", "Appomattox Court House", "Atlanta"],
    "answer": "Fort Sumter",
    "hint": "It is a sea fort located in the harbor of Charleston, South Carolina.",
    "explanation": "The bombardment of Fort Sumter in Charleston Harbor, South Carolina on April 12, 1861, marked the official start of the American Civil War."
  },
  {
    "id": "g5-hist-002",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "history",
    "standard": "SS5H2.b",
    "difficulty": 0.5,
    "text": "Which invention by Thomas Edison changed American homes and industries by providing reliable light?",
    "choices": ["The incandescent light bulb", "The telegraph", "The cotton gin", "The steam locomotive"],
    "answer": "The incandescent light bulb",
    "hint": "It replaced oil lanterns and gas lamps with safe electric illumination.",
    "explanation": "Thomas Edison perfected the practical incandescent electric light bulb in 1879, transforming daily life and industry."
  },
  {
    "id": "g5-read-001",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "reading",
    "standard": "ELAGSE5RL1",
    "difficulty": 0.4,
    "text": "What type of figurative language is used in the phrase: 'The wind whispered through the trees'?",
    "choices": ["Personification", "Simile", "Hyperbole", "Alliteration"],
    "answer": "Personification",
    "hint": "Notice that a non-human element (the wind) is given a human action (whispering).",
    "explanation": "Personification gives human traits, actions, or qualities to inanimate objects or nature."
  },
  {
    "id": "g5-stem-001",
    "grade": 5,
    "gradeBand": "3-5",
    "subject": "stem",
    "standard": "S5CS4",
    "difficulty": 0.5,
    "text": "In computer programming, what is a set of step-by-step instructions designed to solve a problem called?",
    "choices": ["An algorithm", "A variable", "A loop", "A pixel"],
    "answer": "An algorithm",
    "hint": "Think of it like a clear recipe that a computer follows in exact order.",
    "explanation": "An algorithm is an ordered sequence of instructions or rules followed to complete a task or solve a calculation."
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

    print(f"✅ Successfully merged Grade 5 items! Total items in grade5.json: {len(merged)}")

if __name__ == "__main__":
    main()
