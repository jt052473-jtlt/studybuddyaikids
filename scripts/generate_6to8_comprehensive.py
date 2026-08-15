#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Comprehensive Grades 6, 7, and 8 Georgia Curriculum Generator & Validator
Generates rich standard-aligned question decks for Middle School Grades 6, 7, & 8 across Math, Science, Georgia Studies, Reading/ELA, and STEM.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MID_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "middle_68")
os.makedirs(MID_DIR, exist_ok=True)

def generate_grade6_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 6)
    math = [
        ("MGSE6.RP.1", 0.6, "A bakery uses 3 cups of flour for every 2 cups of sugar. What is the ratio of flour to sugar?", ["2:3", "3:2", "3:5", "2:5"], "3:2", "Put flour count first, then sugar count!", "The ratio of flour (3) to sugar (2) is 3:2."),
        ("MGSE6.RP.3", 0.6, "If a car travels 150 miles on 5 gallons of gas, what is its unit rate in miles per gallon?", ["25 mpg", "30 mpg", "35 mpg", "40 mpg"], "30 mpg", "Divide 150 miles by 5 gallons!", "150 ÷ 5 = 30 miles per gallon."),
        ("MGSE6.NS.3", 0.6, "Evaluate: 14.25 + 6.75", ["20.00", "21.00", "21.50", "20.50"], "21.00", "Line up decimal points and add!", "14.25 + 6.75 = 21.00."),
        ("MGSE6.EE.2", 0.6, "Evaluate the expression 3x + 5 when x = 4.", ["12", "17", "20", "23"], "17", "Substitute 4 for x: 3(4) + 5!", "3 x 4 = 12, then 12 + 5 = 17."),
        ("MGSE6.EE.7", 0.6, "Solve for y: y - 8 = 15", ["7", "21", "23", "25"], "23", "Add 8 to both sides!", "y = 15 + 8 = 23."),
        ("MGSE6.SP.4", 0.6, "What is the median of the data set: 3, 5, 7, 9, 11?", ["5", "7", "9", "35"], "7", "The median is the middle number when ordered!", "7 is the middle number.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"6-math-{idx:03d}", "grade": 6, "gradeBand": "6-8", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Earth Science Grade 6)
    sci = [
        ("S6E1", 0.6, "Which planet in our solar system is largest in diameter and mass?", ["Saturn", "Jupiter", "Neptune", "Earth"], "Jupiter", "It is the giant gas planet with the Red Spot!", "Jupiter is the largest planet in our solar system."),
        ("S6E5", 0.6, "What geologic process drives plate tectonics in Earth's mantle?", ["Convection currents", "Conduction", "Radiation", "Solar heat"], "Convection currents", "Hot magma rises and cooler magma sinks!", "Convection currents in the mantle move tectonic plates."),
        ("S6E3", 0.6, "Where is the majority of Earth's liquid freshwater stored?", ["Glaciers and Ice Caps", "Groundwater", "Lakes and Rivers", "Atmosphere"], "Glaciers and Ice Caps", "Most freshwater is frozen at the poles!", "Over 68% of Earth's freshwater is trapped in glaciers."),
        ("S6E5", 0.6, "Which rock type is formed from cooled magma or lava?", ["Igneous", "Sedimentary", "Metamorphic", "Fossiliferous"], "Igneous", "Think of volcanic lava cooling!", "Igneous rocks form from cooling molten rock.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"6-science-{idx:03d}", "grade": 6, "gradeBand": "6-8", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SOCIAL STUDIES (GSE Social Studies Grade 6)
    soc = [
        ("SS6H1", 0.6, "What tragic 1989 environmental disaster occurred when an oil tanker ran aground off Prince William Sound in Alaska?", ["Exxon Valdez oil spill", "Chernobyl disaster", "Deepwater Horizon", "Dust Bowl"], "Exxon Valdez oil spill", "A giant oil tanker spilled crude oil!", "The Exxon Valdez spilled millions of gallons of oil."),
        ("SS6G1", 0.6, "Which mountain range stretches across eastern North America from Canada to Georgia?", ["Appalachian Mountains", "Rocky Mountains", "Andes Mountains", "Alps"], "Appalachian Mountains", "Northern Georgia contains the southern tail of these mountains!", "The Appalachians extend from Canada down into Georgia.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"6-history-{idx:03d}", "grade": 6, "gradeBand": "6-8", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 6)
    ela = [
        ("ELAGSE6RL3", 0.6, "The peak point of highest tension or action in a story plot is called the:", ["Exposition", "Rising Action", "Climax", "Resolution"], "Climax", "It is the major turning point!", "The climax is the peak emotional turning point of a narrative.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"6-reading-{idx:03d}", "grade": 6, "gradeBand": "6-8", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 6)
    stem = [
        ("STEM6.1", 0.6, "In Python programming, what data type stores text characters inside quotes?", ["String", "Integer", "Boolean", "Float"], "String", "Text enclosed in 'quotes'!", "Strings store text character sequences in code.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"6-stem-{idx:03d}", "grade": 6, "gradeBand": "6-8", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    return items

def generate_grade7_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 7)
    math = [
        ("MGSE7.RP.2", 0.7, "A truck travels 210 miles in 3.5 hours. What is its unit rate of speed?", ["50 mph", "60 mph", "65 mph", "70 mph"], "60 mph", "Divide total miles by total hours (210 ÷ 3.5)!", "210 ÷ 3.5 = 60 miles per hour."),
        ("MGSE7.NS.1", 0.7, "Solve: -12 + 25", ["-37", "-13", "13", "37"], "13", "Start at -12 on number line and add 25!", "-12 + 25 = 13."),
        ("MGSE7.EE.4", 0.7, "Solve the linear equation: 3x - 7 = 14", ["x = 5", "x = 7", "x = 9", "x = 11"], "x = 7", "Add 7 to both sides (3x = 21), then divide by 3!", "3x = 21, so x = 7."),
        ("MGSE7.G.4", 0.7, "What is the area of a circle with a radius of 5 cm? (Use A = πr², π ≈ 3.14)", ["15.7 sq cm", "31.4 sq cm", "78.5 sq cm", "100 sq cm"], "78.5 sq cm", "Multiply 3.14 x 5² = 3.14 x 25!", "3.14 x 25 = 78.5 sq cm."),
        ("MGSE7.SP.1", 0.7, "Which sampling method provides an unbiased, representative sample of school cafeteria preferences?", ["Asking only senior athletes", "Surveying every 5th student entering cafeteria", "Asking teachers", "Surveying art club members"], "Surveying every 5th student entering cafeteria", "Systematic random selection prevents bias!", "Selecting every 5th student gives an unbiased sample.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"7-math-{idx:03d}", "grade": 7, "gradeBand": "6-8", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Life Science Grade 7)
    sci = [
        ("S7L2", 0.7, "Which cell organelle acts as the 'control center' storing genetic DNA?", ["Nucleus", "Mitochondria", "Ribosome", "Golgi Body"], "Nucleus", "It directs all cell activities!", "The nucleus contains DNA and controls cell operations."),
        ("S7L3", 0.7, "In pea plants, tall (T) is dominant over short (t). What height will a plant with genotype Tt have?", ["Short", "Tall", "Medium", "Unknown"], "Tall", "Dominant T masks recessive t!", "The dominant T allele produces a tall phenotype."),
        ("S7L4", 0.7, "In an ecological energy pyramid, which group of organisms occupies the base level?", ["Producers (Plants)", "Primary Consumers", "Secondary Consumers", "Apex Predators"], "Producers (Plants)", "They convert solar energy into biomass!", "Producers occupy the base first trophic level."),
        ("S7L5", 0.7, "What process proposed by Charles Darwin explains how organisms with advantageous traits survive and reproduce?", ["Natural Selection", "Selective Breeding", "Metamorphosis", "Mitosis"], "Natural Selection", "Survival of the fittest adapted organisms!", "Natural selection favors beneficial survival traits.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"7-science-{idx:03d}", "grade": 7, "gradeBand": "6-8", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SOCIAL STUDIES (GSE Social Studies Grade 7)
    soc = [
        ("SS7H1", 0.7, "What ancient overland trade network connected East Asia with Europe for silk and spices?", ["Silk Road", "Trans-Saharan Route", "Royal Road", "Panama Canal"], "Silk Road", "Named after the silk woven in China!", "The Silk Road was an ancient trade route connecting Asia and Europe.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"7-history-{idx:03d}", "grade": 7, "gradeBand": "6-8", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 7)
    ela = [
        ("ELAGSE7RI8", 0.7, "An author's personal stance or perspective on an argument is called their:", ["Point of View", "Dialogue", "Hyperbole", "Alliteration"], "Point of View", "How does the author view the issue?", "Point of view reflects the author's argument and perspective.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"7-reading-{idx:03d}", "grade": 7, "gradeBand": "6-8", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 7)
    stem = [
        ("STEM7.1", 0.7, "Which logic gate outputs TRUE only when BOTH Input A AND Input B are TRUE?", ["AND gate", "OR gate", "NOT gate", "XOR gate"], "AND gate", "Both inputs must be active!", "An AND gate requires both inputs to be true.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"7-stem-{idx:03d}", "grade": 7, "gradeBand": "6-8", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    return items

def generate_grade8_deck():
    items = []

    # MATH (Georgia Reveal Math Grade 8)
    math = [
        ("MGSE8.EE.1", 0.8, "Simplify the exponential expression: (3^4) x (3^5)", ["3^9", "3^20", "9^9", "9^20"], "3^9", "When multiplying powers with same base, add exponents 4 + 5!", "3^(4+5) = 3^9."),
        ("MGSE8.EE.7", 0.8, "Solve for x: 6x - 4 = 2x + 12", ["x = 2", "x = 4", "x = 6", "x = 8"], "x = 4", "Subtract 2x from both sides (4x - 4 = 12), add 4 (4x = 16), divide by 4!", "4x = 16, so x = 4."),
        ("MGSE8.F.1", 0.8, "Which set of ordered pairs defines a mathematical function?", ["{(1,2), (1,3), (2,4)}", "{(2,5), (3,5), (4,6)}", "{(3,1), (3,2), (3,3)}", "{(5,0), (5,1), (6,2)}"], "{(2,5), (3,5), (4,6)}", "A function has exactly one output (y) for each input (x)!", "Each x-value (2, 3, 4) maps to only one y-value."),
        ("MGSE8.G.7", 0.8, "Using the Pythagorean Theorem (a² + b² = c²), find the hypotenuse length of a right triangle with leg lengths 9 cm and 12 cm.", ["15 cm", "18 cm", "21 cm", "225 cm"], "15 cm", "9² + 12² = 81 + 144 = 225. √225 = 15!", "√225 = 15 cm."),
        ("MGSE8.EE.6", 0.8, "In the linear equation y = 3x + 2, what is the slope (m) of the line?", ["2", "3", "3x", "5"], "3", "In slope-intercept form y = mx + b, m is the slope!", "The coefficient of x is 3.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(math, start=1):
        items.append({"id": f"8-math-{idx:03d}", "grade": 8, "gradeBand": "6-8", "subject": "math", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # SCIENCE (GSE Physical Science Grade 8)
    sci = [
        ("S8P1", 0.8, "Which positively charged subatomic particle is located inside the atomic nucleus?", ["Proton", "Neutron", "Electron", "Photon"], "Proton", "Protons have positive charge!", "Protons reside in the nucleus with positive charge."),
        ("S8P3", 0.8, "According to Newton's First Law of Motion, an object in motion will stay in motion unless acted upon by:", ["Inertia", "An unbalanced force", "Gravity only", "Speed"], "An unbalanced force", "An external net force is required!", "Unbalanced forces change an object's motion."),
        ("S8P4", 0.8, "Which electromagnetic waves have the highest frequency and shortest wavelength?", ["Gamma rays", "Radio waves", "Visible light", "Microwaves"], "Gamma rays", "High energy and shortest wavelength!", "Gamma rays possess the highest energy and frequency.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(sci, start=1):
        items.append({"id": f"8-science-{idx:03d}", "grade": 8, "gradeBand": "6-8", "subject": "science", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # GEORGIA STUDIES (Grade 8 GSE Social Studies SS8H1 - SS8H12)
    soc = [
        ("SS8H1", 0.8, "Which Spanish conquistador led the first European exploration through Georgia in 1540 seeking gold?", ["Hernando de Soto", "Christopher Columbus", "Juan Ponce de León", "James Oglethorpe"], "Hernando de Soto", "He introduced horses and armor to Native Americans!", "Hernando de Soto explored Georgia in 1540."),
        ("SS8H2", 0.8, "What three motives were stated in the Charter of 1732 for founding the Georgia colony?", ["Charity, Economics, Defense", "Gold, Glory, God", "Industry, Trade, Mining", "Religion, Shipping, Farming"], "Charity, Economics, Defense", "C-E-D: Help poor, mercantilism trade, defense buffer!", "Oglethorpe's charter cited Charity, Economics, and Defense."),
        ("SS8H3", 0.8, "Which 1779 Revolutionary War battle in Georgia was a victory for Patriots led by Elijah Clarke?", ["Battle of Kettle Creek", "Siege of Savannah", "Battle of Bloody Marsh", "Battle of Chickamauga"], "Battle of Kettle Creek", "Fought in Wilkes County, GA!", "Kettle Creek was a major Patriot victory in GA."),
        ("SS8H6", 0.8, "What Civil War battle fought in north Georgia in 1863 was the second deadliest battle of the war?", ["Battle of Chickamauga", "Battle of Atlanta", "Battle of Kettle Creek", "Siege of Savannah"], "Battle of Chickamauga", "Fought near Chattanooga, TN!", "Chickamauga was the largest battle fought in Georgia."),
        ("SS8H7", 0.8, "Which Atlanta newspaper editor championed the concept of the 'New South' promoting industrial growth?", ["Henry Grady", "Booker T. Washington", "W.E.B. DuBois", "Tom Watson"], "Henry Grady", "Editor of the Atlanta Constitution!", "Henry Grady promoted southern industrialization."),
        ("SS8H11", 0.8, "Which Atlanta mayor integrated City Hall and helped bring major league sports (Braves, Falcons, Hawks) to Atlanta in the 1960s?", ["Ivan Allen Jr.", "William B. Hartsfield", "Maynard Jackson", "Andrew Young"], "Ivan Allen Jr.", "He removed segregated signs from City Hall!", "Mayor Ivan Allen Jr. led Atlanta's modern growth.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(soc, start=1):
        items.append({"id": f"8-history-{idx:03d}", "grade": 8, "gradeBand": "6-8", "subject": "history", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # READING / ELA (GSE ELA Grade 8)
    ela = [
        ("ELAGSE8RL4", 0.8, "Attributing human actions or emotions to non-human elements (e.g., 'The thunder grumbled angrily') is:", ["Personification", "Alliteration", "Onomatopoeia", "Hyperbole"], "Personification", "Giving human traits to non-human objects!", "Personification gives human characteristics to non-living things.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(ela, start=1):
        items.append({"id": f"8-reading-{idx:03d}", "grade": 8, "gradeBand": "6-8", "subject": "reading", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

    # STEM (Grade 8)
    stem = [
        ("STEM8.1", 0.8, "Which geometric shape provides the maximum structural rigidity and strength in bridge trusses?", ["Triangle", "Square", "Circle", "Rectangle"], "Triangle", "Trusses on bridges use this shape!", "Triangles distribute forces evenly and resist deformation.")
    ]
    for idx, (std, diff, text, choices, ans, hint, exp) in enumerate(stem, start=1):
        items.append({"id": f"8-stem-{idx:03d}", "grade": 8, "gradeBand": "6-8", "subject": "stem", "standard": std, "difficulty": diff, "text": text, "choices": choices, "answer": ans, "hint": hint, "explanation": exp})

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
    g6 = generate_grade6_deck()
    g7 = generate_grade7_deck()
    g8 = generate_grade8_deck()

    g6_file = os.path.join(MID_DIR, "grade6.json")
    g7_file = os.path.join(MID_DIR, "grade7.json")
    g8_file = os.path.join(MID_DIR, "grade8.json")

    validate(g6, "Grade 6 Deck")
    validate(g7, "Grade 7 Deck")
    validate(g8, "Grade 8 Deck")

    with open(g6_file, "w", encoding="utf-8") as f:
        json.dump(g6, f, indent=2, ensure_ascii=False)

    with open(g7_file, "w", encoding="utf-8") as f:
        json.dump(g7, f, indent=2, ensure_ascii=False)

    with open(g8_file, "w", encoding="utf-8") as f:
        json.dump(g8, f, indent=2, ensure_ascii=False)

    print("🎉 Grades 6, 7, and 8 comprehensive Georgia decks written successfully!")

if __name__ == "__main__":
    main()
