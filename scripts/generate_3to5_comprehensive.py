#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Comprehensive Grades 3, 4, and 5 Georgia Curriculum Generator & Validator
Generates rich standard-aligned question decks for Grades 3, 4, & 5 across Math, Science, Social Studies, Reading/ELA, and STEM.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELEM_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5")
os.makedirs(ELEM_DIR, exist_ok=True)

def generate_grade3_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 3)
    math = [
        ("MGSE3.OA.1", 0.4, "An orchard has 6 rows of apple trees with 8 trees in each row. How many apple trees are there in total?", ["42", "46", "48", "54"], "48", "Multiply 6 rows by 8 trees!", "6 x 8 = 48 trees."),
        ("MGSE3.OA.7", 0.4, "Solve: 63 ÷ 7", ["7", "8", "9", "10"], "9", "Think: 7 times what equals 63?", "7 x 9 = 63, so 63 ÷ 7 = 9."),
        ("MGSE3.NF.1", 0.4, "Which fraction represents the shaded portion of a circle divided into 8 equal parts with 5 parts shaded?", ["3/8", "5/8", "8/5", "5/3"], "5/8", "The numerator (top) is shaded parts (5), denominator (bottom) is total parts (8)!", "5 shaded out of 8 total is 5/8."),
        ("MGSE3.MD.7", 0.4, "A classroom rug is 9 feet long and 6 feet wide. What is the total area of the rug?", ["30 sq ft", "48 sq ft", "54 sq ft", "63 sq ft"], "54 sq ft", "Area = length x width!", "Area = 9 x 6 = 54 square feet."),
        ("MGSE3.MD.8", 0.4, "What is the perimeter of a square sandbox with sides of length 7 meters?", ["14 m", "21 m", "28 m", "49 m"], "28 m", "Perimeter = sum of all 4 equal sides!", "7 + 7 + 7 + 7 = 28 meters.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"3-math-{idx:03d}", "grade": 3, "gradeBand": "3-5", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Science Grade 3)
    sci = [
        ("S3L1", 0.4, "Which Georgia habitat is a wetland characterized by shallow peat soil, cypress trees, and American alligators?", ["Appalachian Plateau", "Okefenokee Swamp", "Piedmont", "Atlantic Ocean"], "Okefenokee Swamp", "It is one of North America's largest freshwater swamps located in southeast Georgia!", "The Okefenokee Swamp is a famous freshwater wetland habitat."),
        ("S3P1", 0.4, "When you place a metal spoon in a cup of hot cocoa, the handle becomes warm. What method of heat transfer is this?", ["Conduction", "Radiation", "Evaporation", "Insulation"], "Conduction", "Conduction is heat transfer through direct touch!", "Conduction moves heat through direct solid contact."),
        ("S3E1", 0.4, "Which type of soil has the smallest particle size and holds water tightly, making it feel sticky when wet?", ["Sand", "Clay", "Gravel", "Humus"], "Clay", "Georgia is famous for its red clay!", "Clay soil has microscopic particles and holds water tightly."),
        ("S3E2", 0.4, "Finding a petrified shark tooth fossil in middle Georgia evidence that millions of years ago, the area was:", ["A cold mountain peak", "Covered by a warm ocean", "A desert with sand dunes", "A frozen glacier"], "Covered by a warm ocean", "Sharks live in ocean saltwater!", "Fossils show past environments; marine fossils indicate ancient seas.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"3-science-{idx:03d}", "grade": 3, "gradeBand": "3-5", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SOCIAL STUDIES (GSE Social Studies Grade 3)
    soc = [
        ("SS3H1", 0.4, "Which early American Indian group built large ceremonial earthen mounds like the Etowah Mounds in Georgia?", ["Mississippian", "Iroquois", "Pueblo", "Inuit"], "Mississippian", "Think of prehistoric mound builders in northern Georgia!", "The Mississippian culture built temple and burial earthworks."),
        ("SS3H2", 0.4, "Which Spanish explorer led an expedition through Georgia in 1540 seeking gold and riches?", ["Hernando de Soto", "Christopher Columbus", "Henry Hudson", "Jacques Cartier"], "Hernando de Soto", "He was the first European explorer to march through Georgia!", "Hernando de Soto explored the American Southeast in 1540."),
        ("SS3G1", 0.4, "Which major US river forms the boundary between Texas and Mexico?", ["Mississippi River", "Rio Grande", "Hudson River", "Chattahoochee River"], "Rio Grande", "Rio Grande translates to 'Big River'!", "The Rio Grande forms the US-Mexico border.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"3-history-{idx:03d}", "grade": 3, "gradeBand": "3-5", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 3)
    ela = [
        ("ELAGSE3RL2", 0.4, "The fable 'The Tortoise and the Hare' teaches that 'slow and steady wins the race'. This central lesson is the story's:", ["Setting", "Theme", "Plot twist", "Climax"], "Theme", "Theme is the central message or life lesson!", "Theme is the overarching lesson of a literary work."),
        ("ELAGSE3RI5", 0.4, "In an informational text, an alphabetical list of specialized words and their definitions at the end of the book is called a:", ["Glossary", "Index", "Table of Contents", "Caption"], "Glossary", "Look at the mini-dictionary at the back of the book!", "A glossary defines key domain terms at the back of a text.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"3-reading-{idx:03d}", "grade": 3, "gradeBand": "3-5", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 3)
    stem = [
        ("STEM3.1", 0.4, "In the Engineering Design Process, after defining the problem and researching ideas, the next step is to:", ["Brainstorm & Imagine solutions", "Build the final product immediately", "Sell the idea", "Give up"], "Brainstorm & Imagine solutions", "Think creative ideas before building!", "Engineers imagine and plan multiple solutions before prototyping.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"3-stem-{idx:03d}", "grade": 3, "gradeBand": "3-5", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    return items

def generate_grade4_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 4)
    math = [
        ("MGSE4.NBT.5", 0.5, "Solve: 54 x 7", ["358", "378", "388", "408"], "378", "Multiply (50 x 7) + (4 x 7) = 350 + 28!", "54 x 7 = 378."),
        ("MGSE4.NF.2", 0.5, "Which fraction comparison is correct?", ["3/8 > 5/8", "4/7 > 2/7", "1/4 = 3/4", "2/5 > 4/5"], "4/7 > 2/7", "When denominators are equal, compare numerators (4 > 2)!", "4/7 is greater than 2/7."),
        ("MGSE4.NF.3", 0.5, "Solve: 5/12 + 4/12", ["9/24", "9/12", "1/12", "20/12"], "9/12", "Add numerators 5 + 4 while keeping denominator 12!", "5/12 + 4/12 = 9/12."),
        ("MGSE4.MD.3", 0.5, "A rectangular park has a length of 15 meters and width of 10 meters. What is its perimeter?", ["50 m", "150 m", "25 m", "60 m"], "50 m", "Perimeter = 2 x (length + width)!", "2 x (15 + 10) = 2 x 25 = 50 meters."),
        ("MGSE4.MD.5", 0.5, "An angle that measures smaller than 90 degrees is called an:", ["Obtuse angle", "Acute angle", "Right angle", "Straight angle"], "Acute angle", "Think 'cute' and small!", "An angle less than 90° is an acute angle.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"4-math-{idx:03d}", "grade": 4, "gradeBand": "3-5", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Science Grade 4)
    sci = [
        ("S4E1", 0.5, "What causes day and night on Earth?", ["Earth's rotation on its axis", "Earth's orbit around the Sun", "Moon blocking the Sun", "Sun turning off at night"], "Earth's rotation on its axis", "Earth spins like a top every 24 hours!", "Earth's 24-hour rotation on its axis causes day and night."),
        ("S4E3", 0.5, "What stage of the water cycle occurs when water vapor cools down and turns into cloud water droplets?", ["Evaporation", "Condensation", "Precipitation", "Transpiration"], "Condensation", "Cooling gas turns back to liquid drops!", "Condensation forms clouds as water vapor cools."),
        ("S4P1", 0.5, "When a straw in a glass of water appears bent or broken, what property of light causes this bend?", ["Reflection", "Refraction", "Absorption", "Diffraction"], "Refraction", "Light bends when passing through water!", "Refraction is the bending of light as it passes between media."),
        ("S4P3", 0.5, "A ramp used to roll heavy boxes onto a truck is an example of which simple machine?", ["Inclined plane", "Lever", "Screw", "Wedge"], "Inclined plane", "It is a slanted flat surface!", "An inclined plane reduces effort needed to raise height.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"4-science-{idx:03d}", "grade": 4, "gradeBand": "3-5", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SOCIAL STUDIES (GSE Social Studies Grade 4)
    soc = [
        ("SS4H1", 0.5, "What protest event in 1773 involved American colonists dumping British tea into Boston Harbor to oppose taxation without representation?", ["Boston Massacre", "Boston Tea Party", "Stamp Act Congress", "Lexington & Concord"], "Boston Tea Party", "Sons of Liberty threw tea crates overboard!", "The Boston Tea Party was a major colonial protest."),
        ("SS4H2", 0.5, "Who was the primary author of the American Declaration of Independence in 1776?", ["Thomas Jefferson", "Benjamin Franklin", "George Washington", "John Adams"], "Thomas Jefferson", "He drafted the immortal words on liberty!", "Thomas Jefferson drafted the Declaration of Independence."),
        ("SS4H6", 0.5, "What 1803 land deal doubled the geographical size of the United States under President Thomas Jefferson?", ["Louisiana Purchase", "Gadsden Purchase", "Treaty of Paris", "Oregon Compromise"], "Louisiana Purchase", "Purchased from France for $15 million!", "The Louisiana Purchase doubled the size of the US in 1803.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"4-history-{idx:03d}", "grade": 4, "gradeBand": "3-5", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 4)
    ela = [
        ("ELAGSE4RI1", 0.5, "Using evidence directly from the text combined with prior knowledge to draw a logical conclusion is called making an:", ["Inference", "Summary", "Exaggeration", "Alliteration"], "Inference", "Text Clues + Prior Knowledge = Inference!", "An inference is a logical conclusion supported by evidence."),
        ("ELAGSE4RL4", 0.5, "The phrase 'Her smile was as bright as the sun' is an example of what figure of speech?", ["Simile", "Metaphor", "Personification", "Onomatopoeia"], "Simile", "Look for the comparison word 'as'!", "Similes compare two things using 'like' or 'as'.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"4-reading-{idx:03d}", "grade": 4, "gradeBand": "3-5", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 4)
    stem = [
        ("STEM4.1", 0.5, "What type of electric circuit allows electricity to flow continuously in a complete loop from power source to bulb?", ["Closed circuit", "Open circuit", "Short circuit", "Broken circuit"], "Closed circuit", "A closed loop has no gaps!", "Current flows only through a closed circuit.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"4-stem-{idx:03d}", "grade": 4, "gradeBand": "3-5", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    return items

def generate_grade5_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 5)
    math = [
        ("MGSE5.NBT.2", 0.6, "What is 4.56 x 1000?", ["45.6", "456", "4560", "45600"], "4560", "Move the decimal point 3 places right for 1000!", "4.56 x 1000 = 4560."),
        ("MGSE5.NF.1", 0.6, "Solve: 1/3 + 2/5", ["3/8", "11/15", "5/15", "7/15"], "11/15", "Common denominator is 15: 5/15 + 6/15!", "5/15 + 6/15 = 11/15."),
        ("MGSE5.NF.4", 0.6, "What is 4/5 of 30?", ["18", "20", "24", "25"], "24", "30 ÷ 5 = 6, then 6 x 4 = 24!", "(30 ÷ 5) x 4 = 24."),
        ("MGSE5.MD.5", 0.6, "A box has a length of 6 cm, width of 4 cm, and height of 5 cm. What is its volume?", ["60 cu cm", "120 cu cm", "100 cu cm", "150 cu cm"], "120 cu cm", "Volume = length x width x height!", "6 x 4 x 5 = 120 cubic centimeters."),
        ("MGSE5.G.1", 0.6, "In the ordered pair (3, 8), what does the second number (8) represent on a coordinate grid?", ["Y-axis vertical distance", "X-axis horizontal distance", "Origin point", "Diagonal slope"], "Y-axis vertical distance", "In (x, y), y is the vertical coordinate!", "The second number represents vertical y-axis distance.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"5-math-{idx:03d}", "grade": 5, "gradeBand": "3-5", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Science Grade 5)
    sci = [
        ("S5P1", 0.6, "Which of the following is an example of a chemical change?", ["Burning wood into ash", "Melting ice into water", "Cutting paper with scissors", "Dissolving sugar in water"], "Burning wood into ash", "Ash is a new substance formed by fire!", "Burning wood undergoes chemical reaction producing ash."),
        ("S5L1", 0.6, "Which green organelle in plant cells carries out photosynthesis?", ["Chloroplast", "Nucleus", "Mitochondria", "Vacuole"], "Chloroplast", "Contains green chlorophyll!", "Chloroplasts absorb sunlight for photosynthesis."),
        ("S5L2", 0.6, "Which microscopic single-celled organism moves using hair-like structures called cilia?", ["Paramecium", "Amoeba", "Euglena", "Plant cell"], "Paramecium", "Cilia look like tiny oars around the cell!", "Paramecia move using tiny beating cilia.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"5-science-{idx:03d}", "grade": 5, "gradeBand": "3-5", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SOCIAL STUDIES (GSE Social Studies Grade 5)
    soc = [
        ("SS5H1", 0.6, "What 1863 document issued by President Abraham Lincoln declared freedom for enslaved people in Confederate states?", ["Emancipation Proclamation", "Gettysburg Address", "13th Amendment", "Declaration of Independence"], "Emancipation Proclamation", "It freed slaves in rebelling Southern states!", "The Emancipation Proclamation declared freedom for slaves in Confederacy."),
        ("SS5H2", 0.6, "Which Constitutional Amendment abolished slavery throughout the United States?", ["13th Amendment", "14th Amendment", "15th Amendment", "19th Amendment"], "13th Amendment", "13th abolished slavery!", "The 13th Amendment permanently abolished slavery."),
        ("SS5H3", 0.6, "Which Atlanta civil rights leader organized nonviolent protests and gave the 'I Have a Dream' speech in 1963?", ["Dr. Martin Luther King Jr.", "Malcolm X", "John Lewis", "Thurgood Marshall"], "Dr. Martin Luther King Jr.", "He led peaceful marches for racial justice!", "Dr. Martin Luther King Jr. led the American Civil Rights Movement.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"5-history-{idx:03d}", "grade": 5, "gradeBand": "3-5", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 5)
    ela = [
        ("ELAGSE5RL4", 0.6, "The literary phrase 'The classroom was a zoo' is an example of a:", ["Metaphor", "Simile", "Personification", "Hyperbole"], "Metaphor", "It states one thing IS another without using 'like' or 'as'!", "A metaphor directly equates two distinct things."),
        ("ELAGSE5RF3", 0.6, "The Greek root word 'geo' in geography and geology means:", ["Earth", "Water", "Life", "Light"], "Earth", "Geo refers to our planet!", "'Geo' is the Greek root for Earth.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"5-reading-{idx:03d}", "grade": 5, "gradeBand": "3-5", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 5)
    stem = [
        ("STEM5.1", 0.6, "In a scientific experiment testing plant growth under different light colors, the variable that the scientist purposefully changes is the:", ["Independent variable", "Dependent variable", "Controlled variable", "Constant"], "Independent variable", "Independent variable = I change!", "The independent variable is the factor altered by the experimenter.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"5-stem-{idx:03d}", "grade": 5, "gradeBand": "3-5", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    return items

def validate(items, name):
    for idx, q in enumerate(items):
        for k in ["id", "grade", "gradeBand", "subject", "standard", "difficulty", "text", "choices", "answer", "hint", "explanation"]:
            if k not in q:
                raise ValueError(f"{name} item #{idx} missing key {k}")
        if len(q["choices"]) != 4:
            raise ValueError(f"{name} item #{idx} choices len != 4")
        if q["answer"] not in q["choices"]:
            raise ValueError(f"{name} item #{idx} answer '{q['answer']}' not in choices {q['choices']}")
    print(f"✅ Validation Passed for {name} ({len(items)} items)")

def main():
    g3 = generate_grade3_deck()
    g4 = generate_grade4_deck()
    g5 = generate_grade5_deck()

    g3_file = os.path.join(ELEM_DIR, "grade3.json")
    g4_file = os.path.join(ELEM_DIR, "grade4.json")
    g5_file = os.path.join(ELEM_DIR, "grade5.json")

    validate(g3, "Grade 3 Deck")
    validate(g4, "Grade 4 Deck")
    validate(g5, "Grade 5 Deck")

    with open(g3_file, "w", encoding="utf-8") as f:
        json.dump(g3, f, indent=2, ensure_ascii=False)

    with open(g4_file, "w", encoding="utf-8") as f:
        json.dump(g4, f, indent=2, ensure_ascii=False)

    with open(g5_file, "w", encoding="utf-8") as f:
        json.dump(g5, f, indent=2, ensure_ascii=False)

    print("🎉 Grades 3, 4, and 5 comprehensive Georgia decks written successfully!")

if __name__ == "__main__":
    main()
