#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Comprehensive Grade 1 and Grade 2 GSE Curriculum Generator & Validator
Generates rich standard-aligned question decks for Grades 1 & 2 across Math, Science, Reading, and Social Studies.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELEM_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5")
os.makedirs(ELEM_DIR, exist_ok=True)

def generate_grade1_deck():
    items = []
    
    # -----------------------------------------------------------------
    # GRADE 1 MATH (Georgia Standards of Excellence & Reveal Math)
    # -----------------------------------------------------------------
    grade1_math = [
        ("MGSE1.OA.1", 0.2, "Luke has 8 red cars and 5 blue cars. How many toy cars does Luke have in total?", ["11", "12", "13", "14"], "13", "Count 8, then count up 5 more!", "8 + 5 = 13 total cars."),
        ("MGSE1.OA.1", 0.2, "Mia had 14 balloons. 6 of them popped. How many balloons are left?", ["6", "7", "8", "9"], "8", "Start at 14 and count back 6!", "14 - 6 = 8 balloons remaining."),
        ("MGSE1.OA.6", 0.2, "What is 9 + 6?", ["14", "15", "16", "17"], "15", "Think of 9 + 1 = 10, then add 5 more!", "9 + 6 = 15."),
        ("MGSE1.OA.6", 0.2, "What is 16 - 7?", ["8", "9", "10", "11"], "9", "Think: 7 + what number equals 16?", "16 - 7 = 9."),
        ("MGSE1.NBT.2", 0.2, "What number is represented by 2 tens and 5 ones?", ["20", "25", "52", "205"], "25", "2 tens is 20, plus 5 ones!", "2 tens (20) + 5 ones = 25."),
        ("MGSE1.NBT.2", 0.2, "How many tens are in the number 40?", ["2", "3", "4", "40"], "4", "Count by 10s: 10, 20, 30, 40!", "There are 4 tens in 40."),
        ("MGSE1.NBT.3", 0.2, "Which number sentence is true?", ["32 > 45", "18 > 12", "29 = 39", "15 > 20"], "18 > 12", "Compare tens first: 18 has 1 ten and 8 ones, which is greater than 12!", "18 is greater than 12."),
        ("MGSE1.G.1", 0.2, "Which 2D shape has 4 equal sides and 4 square corners?", ["Triangle", "Circle", "Square", "Rectangle"], "Square", "A square has 4 equal sides!", "A square is a 4-sided shape with equal sides."),
        ("MGSE1.G.1", 0.2, "Which 3D shape looks like a round basketball?", ["Sphere", "Cube", "Cylinder", "Cone"], "Sphere", "Think of a completely round ball!", "A sphere is a perfectly round 3D shape."),
        ("MGSE1.MD.2", 0.2, "If a desk is 8 erasers long and a book is 5 erasers long, how much longer is the desk?", ["2 erasers", "3 erasers", "4 erasers", "13 erasers"], "3 erasers", "Subtract 5 from 8!", "8 - 5 = 3 erasers longer.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade1_math, start=1):
        items.append({
            "id": f"1-math-{idx:03d}",
            "grade": 1,
            "gradeBand": "k-2",
            "subject": "math",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 1 SCIENCE (GSE Science Standards)
    # -----------------------------------------------------------------
    grade1_sci = [
        ("S1E1", 0.2, "Which season comes after winter when flowers begin to bloom and weather warms up?", ["Fall", "Summer", "Spring", "Winter"], "Spring", "Think of baby animals and blooming flowers!", "Spring comes after winter and brings warmer weather."),
        ("S1E1", 0.2, "What object in the night sky changes shape from a thin crescent to a bright full circle?", ["Sun", "Moon", "Mars", "Cloud"], "Moon", "It shines in the night sky and has phases!", "The Moon appears to change shape as it orbits Earth."),
        ("S1P1", 0.2, "How is sound produced when a drum is hit with a stick?", ["By vibrations", "By electricity", "By heat", "By magnets"], "By vibrations", "Fast back-and-forth movement creates sound!", "Vibrations of the drumhead create sound waves."),
        ("S1P1", 0.2, "Which material allows sunlight to pass through easily?", ["Clear glass window", "Wooden door", "Metal shield", "Cardboard box"], "Clear glass window", "Think of what you can see through clearly!", "Clear glass is transparent and lets light pass through."),
        ("S1L1", 0.2, "What main needs do green plants require from their environment to survive?", ["Air, water, and sunlight", "Juice and soil only", "Darkness and cold air", "Candy and soda"], "Air, water, and sunlight", "Plants make food using light and water!", "Plants need sunlight, water, and air to grow.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade1_sci, start=1):
        items.append({
            "id": f"1-science-{idx:03d}",
            "grade": 1,
            "gradeBand": "k-2",
            "subject": "science",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 1 SOCIAL STUDIES (GSE Social Studies)
    # -----------------------------------------------------------------
    grade1_soc = [
        ("SS1H1", 0.2, "Which famous American leader served as the 1st President of the United States?", ["George Washington", "Benjamin Franklin", "Thomas Jefferson", "Abraham Lincoln"], "George Washington", "His portrait is on the 1 dollar bill!", "George Washington was the first US President."),
        ("SS1H1", 0.2, "Which American inventor and statesman helped draft the Declaration of Independence and experimented with electricity using a kite?", ["Benjamin Franklin", "George Washington", "Thomas Jefferson", "Alexander Hamilton"], "Benjamin Franklin", "Think of the famous kite experiment!", "Benjamin Franklin was an inventor, writer, and founder."),
        ("SS1G1", 0.2, "On a map or globe, what color is used to represent bodies of water like oceans and rivers?", ["Green", "Blue", "Brown", "Yellow"], "Blue", "Oceans and lakes are drawn with this color!", "Blue represents water on maps and globes."),
        ("SS1CG1", 0.2, "Which community helper drives an engine, wears protective gear, and helps put out fires?", ["Police Officer", "Firefighter", "Mail Carrier", "Librarian"], "Firefighter", "They respond when you call emergency services for fires!", "Firefighters protect communities and extinguish fires."),
        ("SS1CG1", 0.2, "What is a rule created by a city or nation that everyone must follow to stay safe?", ["Law", "Secret", "Game rule", "Wish"], "Law", "Laws keep citizens safe and orderly!", "Laws are safety rules created by governments.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade1_soc, start=1):
        items.append({
            "id": f"1-history-{idx:03d}",
            "grade": 1,
            "gradeBand": "k-2",
            "subject": "history",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 1 READING / ELA (GSE ELA Standards)
    # -----------------------------------------------------------------
    grade1_ela = [
        ("ELAGSE1RF2", 0.2, "Which word rhymes with 'cat'?", ["Dog", "Hat", "Sun", "Bed"], "Hat", "Listen for the matching '-at' ending sound!", "'Hat' and 'cat' share the '-at' rhyming sound."),
        ("ELAGSE1RF3", 0.2, "Which word is spelled correctly for a common sight word?", ["Becus", "Because", "Bikuz", "Bcause"], "Because", "B-E-C-A-U-S-E!", "'Because' is a high-frequency sight word."),
        ("ELAGSE1RL1", 0.2, "In the story of 'The Three Little Pigs', who is the main villain character?", ["The Wise Owl", "The Big Bad Wolf", "The Farmer", "The Friendly Dog"], "The Big Bad Wolf", "He tries to blow down their houses!", "The Big Bad Wolf is the central antagonist character."),
        ("ELAGSE1RL2", 0.2, "What is the main topic or lesson of a story about a mouse helping a lion?", ["Lions are big", "Even small friends can give big help", "Mice eat cheese", "Forests are green"], "Even small friends can give big help", "Think about what the lion learned from the mouse!", "The fable teaches that small friends can provide great help.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade1_ela, start=1):
        items.append({
            "id": f"1-reading-{idx:03d}",
            "grade": 1,
            "gradeBand": "k-2",
            "subject": "reading",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    return items

def generate_grade2_deck():
    items = []

    # -----------------------------------------------------------------
    # GRADE 2 MATH (Georgia Standards of Excellence & Reveal Math)
    # -----------------------------------------------------------------
    grade2_math = [
        ("MGSE2.OA.1", 0.3, "Ethan has 37 marbles. He finds 25 more on the playground. How many marbles does Ethan have in all?", ["52", "60", "62", "65"], "62", "Add ones (7+5 = 12) and tens (30+20 = 50)!", "37 + 25 = 62 marbles."),
        ("MGSE2.OA.1", 0.3, "A bakery baked 64 cupcakes in the morning and sold 28 by noon. How many cupcakes remain?", ["34", "36", "38", "44"], "36", "Subtract 28 from 64!", "64 - 28 = 36 cupcakes."),
        ("MGSE2.NBT.1", 0.3, "What is the expanded form of the number 458?", ["40 + 5 + 8", "400 + 50 + 8", "400 + 5 + 80", "4 + 5 + 8"], "400 + 50 + 8", "Break down by hundreds, tens, and ones!", "458 = 400 + 50 + 8."),
        ("MGSE2.NBT.5", 0.3, "Solve: 48 + 36", ["74", "82", "84", "94"], "84", "8 + 6 = 14 ones, plus 70 tens = 84!", "48 + 36 = 84."),
        ("MGSE2.MD.1", 0.3, "Which measuring tool is best for measuring the length of a classroom pencil?", ["Yardstick", "Inch ruler", "Measuring tape for miles", "Scale"], "Inch ruler", "Pencils are less than 12 inches long!", "An inch ruler is ideal for small hand objects."),
        ("MGSE2.MD.8", 0.3, "Chloe has 2 quarters, 2 dimes, and 1 nickel. How much money does Chloe have?", ["65¢", "70¢", "75¢", "80¢"], "75¢", "2 quarters (50¢) + 2 dimes (20¢) + 1 nickel (5¢)!", "50¢ + 20¢ + 5¢ = 75¢."),
        ("MGSE2.G.1", 0.3, "Which 2D shape has exactly 5 sides and 5 vertices?", ["Pentagon", "Hexagon", "Octagon", "Quadrangle"], "Pentagon", "Penta means five!", "A pentagon is a 5-sided polygon.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade2_math, start=1):
        items.append({
            "id": f"2-math-{idx:03d}",
            "grade": 2,
            "gradeBand": "k-2",
            "subject": "math",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 2 SCIENCE (GSE Science Standards)
    # -----------------------------------------------------------------
    grade2_sci = [
        ("S2P1", 0.3, "What state of matter is water when it is frozen as ice?", ["Solid", "Liquid", "Gas", "Plasma"], "Solid", "Ice has a fixed shape and volume!", "Ice is the solid state of water."),
        ("S2P2", 0.3, "What happens when you bring the North poles of two bar magnets close to each other?", ["They attract (pull together)", "They repel (push apart)", "They melt", "Nothing happens"], "They repel (push apart)", "Like magnetic poles push apart!", "Like poles (N-N or S-S) repel each other."),
        ("S2P2", 0.3, "Which object will be attracted to a magnet?", ["Plastic spoon", "Iron paperclip", "Wooden pencil", "Rubber eraser"], "Iron paperclip", "Magnets attract iron and steel!", "Iron is a magnetic metal attracted to magnets."),
        ("S2L1", 0.3, "What is the stage in a plant's life cycle when a seed absorbs water and starts to sprout roots?", ["Germination", "Pollination", "Harvest", "Photosynthesis"], "Germination", "Think of the seed sprouting!", "Germination is when a seed sprouts into a seedling."),
        ("S2E1", 0.3, "Which weather instrument measures the amount of rainfall during a storm?", ["Rain gauge", "Thermometer", "Wind vane", "Anemometer"], "Rain gauge", "It collects and measures rainwater!", "A rain gauge measures precipitation in inches or millimeters.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade2_sci, start=1):
        items.append({
            "id": f"2-science-{idx:03d}",
            "grade": 2,
            "gradeBand": "k-2",
            "subject": "science",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 2 SOCIAL STUDIES (Georgia Studies Historical Figures & GSE)
    # -----------------------------------------------------------------
    grade2_soc = [
        ("SS2H1", 0.3, "Which English general founded the colony of Georgia in Savannah in 1733?", ["James Oglethorpe", "Tomochichi", "Mary Musgrove", "Sequoyah"], "James Oglethorpe", "He led the 116 colonists on the ship Anne!", "James Oglethorpe founded Georgia in 1733."),
        ("SS2H1", 0.3, "Which Yamacraw Creek Chief welcomed James Oglethorpe and granted land to build Savannah peacefully?", ["Tomochichi", "Sequoyah", "Alexander McGillivray", "William McIntosh"], "Tomochichi", "He was the chief of the Yamacraw Native Americans!", "Chief Tomochichi gave permission to settle Savannah."),
        ("SS2H1", 0.3, "Which trader served as the bilingual interpreter between James Oglethorpe and Chief Tomochichi?", ["Mary Musgrove", "Nancy Hart", "Pocahontas", "Sacagawea"], "Mary Musgrove", "She spoke both English and Creek fluently!", "Mary Musgrove served as key interpreter."),
        ("SS2H1", 0.3, "Which Cherokee scholar created the written Cherokee Syllabary alphabet system?", ["Sequoyah", "Tomochichi", "John Ross", "Major Ridge"], "Sequoyah", "His 85 symbols allowed the Cherokee nation to read and write!", "Sequoyah created the Cherokee writing system."),
        ("SS2H1", 0.3, "Which famous Georgian broke the color barrier in Major League Baseball playing for the Brooklyn Dodgers in 1947?", ["Jackie Robinson", "Jimmy Carter", "Martin Luther King Jr.", "Hank Aaron"], "Jackie Robinson", "He wore jersey number 42!", "Jackie Robinson was born in Cairo, Georgia and broke the MLB color barrier."),
        ("SS2H1", 0.3, "Which Georgian served as Governor of Georgia, 39th President of the United States, and won the Nobel Peace Prize?", ["Jimmy Carter", "James Oglethorpe", "Ellis Arnall", "Carl Vinson"], "Jimmy Carter", "He was born in Plains, Georgia!", "Jimmy Carter served as 39th US President."),
        ("SS2G1", 0.3, "Which Georgia region features rolling red clay hills and contains the state capital of Atlanta?", ["Piedmont", "Blue Ridge", "Coastal Plain", "Appalachian Plateau"], "Piedmont", "Piedmont means 'foot of the mountains'!", "The Piedmont region contains Atlanta and red clay hills.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade2_soc, start=1):
        items.append({
            "id": f"2-history-{idx:03d}",
            "grade": 2,
            "gradeBand": "k-2",
            "subject": "history",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

    # -----------------------------------------------------------------
    # GRADE 2 READING / ELA (GSE ELA Standards)
    # -----------------------------------------------------------------
    grade2_ela = [
        ("ELAGSE2RL1", 0.3, "When reading a story, asking 'Who?' helps you identify the:", ["Setting", "Characters", "Moral lesson", "Title"], "Characters", "Who is performing the actions in the story?", "'Who' refers to story characters."),
        ("ELAGSE2RL3", 0.3, "How a character fixes their central challenge or problem by the end of a story is called the:", ["Conflict", "Resolution", "Setting", "Title"], "Resolution", "It solves the problem at the end!", "The resolution is how the conflict is solved."),
        ("ELAGSE2RI4", 0.3, "What is the antonym (opposite meaning word) of 'difficult'?", ["Hard", "Easy", "Challenging", "Complex"], "Easy", "Find the opposite of hard or difficult!", "'Easy' is the antonym of difficult.")
    ]

    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(grade2_ela, start=1):
        items.append({
            "id": f"2-reading-{idx:03d}",
            "grade": 2,
            "gradeBand": "k-2",
            "subject": "reading",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans,
            "hint": hint,
            "explanation": exp
        })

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
    g1 = generate_grade1_deck()
    g2 = generate_grade2_deck()

    g1_file = os.path.join(ELEM_DIR, "grade1.json")
    g2_file = os.path.join(ELEM_DIR, "grade2.json")

    validate(g1, "Grade 1 Deck")
    validate(g2, "Grade 2 Deck")

    with open(g1_file, "w", encoding="utf-8") as f:
        json.dump(g1, f, indent=2, ensure_ascii=False)

    with open(g2_file, "w", encoding="utf-8") as f:
        json.dump(g2, f, indent=2, ensure_ascii=False)

    print("🎉 Grade 1 and Grade 2 comprehensive Georgia decks written successfully!")

if __name__ == "__main__":
    main()
