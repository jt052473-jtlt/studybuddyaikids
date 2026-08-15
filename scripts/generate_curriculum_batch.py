#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Georgia Standards Curriculum Batch Generator & Validator
Generates standard-aligned question decks for Grades 1 through 8 across Math (Georgia Reveal Math),
Science (GSE Science), Reading (GSE ELA), History (Georgia Studies / GSE Social Studies), and STEM.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRICULUM_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum")
ELEM_DIR = os.path.join(CURRICULUM_DIR, "elementary_k5")
MID_DIR = os.path.join(CURRICULUM_DIR, "middle_68")

os.makedirs(ELEM_DIR, exist_ok=True)
os.makedirs(MID_DIR, exist_ok=True)

def get_grade_band(grade):
    if grade in [1, 2]:
        return "k-2"
    elif grade in [3, 4, 5]:
        return "3-5"
    else:
        return "6-8"

# Curriculum Knowledge Engine with Georgia Standards of Excellence (GSE)
def generate_grade_questions(grade):
    band = get_grade_band(grade)
    questions = []

    # -------------------------------------------------------------
    # 1. MATH (Georgia Reveal Math Progression)
    # -------------------------------------------------------------
    if grade == 1:
        math_templates = [
            ("MGSE1.OA.1", 0.2, "Sam has 4 apples and picks 3 more. How many apples does Sam have in total?", ["5", "6", "7", "8"], "7", "Count 4, then count 3 more!", "4 + 3 = 7 apples total."),
            ("MGSE1.OA.2", 0.2, "What is the sum of 5 + 5 + 2?", ["10", "11", "12", "13"], "12", "First add 5 + 5 to get 10, then add 2!", "5 + 5 = 10, and 10 + 2 = 12."),
            ("MGSE1.NBT.2", 0.2, "What number is made of 1 ten and 4 ones?", ["10", "14", "41", "15"], "14", "One ten is 10, plus 4 ones!", "10 + 4 = 14."),
            ("MGSE1.NBT.3", 0.3, "Which comparison is correct?", ["15 > 20", "25 > 19", "30 = 40", "12 > 15"], "25 > 19", "Look at the tens place first!", "25 has 2 tens, which is greater than 19 which has 1 ten."),
            ("MGSE1.MD.1", 0.3, "If a pencil is 6 paperclips long and a crayon is 4 paperclips long, which is longer?", ["Pencil", "Crayon", "They are equal", "Cannot tell"], "Pencil", "Compare 6 to 4!", "6 is greater than 4, so the pencil is longer."),
            ("MGSE1.G.1", 0.3, "How many sides does a triangle have?", ["2", "3", "4", "5"], "3", "Tri means three!", "A triangle has 3 sides and 3 corners.")
        ]
    elif grade == 2:
        math_templates = [
            ("MGSE2.OA.1", 0.3, "Mia has 24 stickers. She gets 15 more for her birthday. How many stickers does Mia have now?", ["35", "38", "39", "40"], "39", "Add 24 + 15 by adding ones (4+5) and tens (20+10)!", "24 + 15 = 39 stickers."),
            ("MGSE2.NBT.1", 0.3, "What is the value of the digit 7 in the number 742?", ["7", "70", "700", "7000"], "700", "Identify the hundreds place!", "7 is in the hundreds place, so its value is 700."),
            ("MGSE2.NBT.5", 0.3, "Solve: 58 - 23", ["32", "35", "36", "45"], "35", "Subtract the ones (8-3) and the tens (5-2)!", "58 - 23 = 35."),
            ("MGSE2.MD.8", 0.4, "Leo has 2 quarters and 1 dime. How much money does Leo have?", ["50¢", "60¢", "65¢", "75¢"], "60¢", "A quarter is 25¢ and a dime is 10¢!", "25¢ + 25¢ = 50¢, plus 10¢ = 60¢."),
            ("MGSE2.G.1", 0.3, "Which 3D shape has 6 flat square faces?", ["Sphere", "Cylinder", "Cube", "Cone"], "Cube", "Think of a playing die!", "A cube has 6 identical square faces.")
        ]
    elif grade == 3:
        math_templates = [
            ("MGSE3.OA.1", 0.4, "There are 4 baskets with 6 apples in each basket. How many apples are there altogether?", ["20", "22", "24", "28"], "24", "Multiply 4 groups by 6 apples!", "4 x 6 = 24 apples."),
            ("MGSE3.OA.7", 0.4, "What is 56 ÷ 8?", ["6", "7", "8", "9"], "7", "Think: what number times 8 equals 56?", "7 x 8 = 56, so 56 ÷ 8 = 7."),
            ("MGSE3.NF.1", 0.4, "What fraction of a pizza is shaded if 3 out of 4 equal slices are eaten?", ["1/4", "2/4", "3/4", "4/3"], "3/4", "The top number (numerator) is the slices eaten!", "3 shaded parts out of 4 total parts equals 3/4."),
            ("MGSE3.MD.7", 0.4, "A garden rectangle has a length of 7 feet and a width of 5 feet. What is its area?", ["12 sq ft", "24 sq ft", "35 sq ft", "40 sq ft"], "35 sq ft", "Multiply length times width for area!", "Area = 7 x 5 = 35 square feet."),
            ("MGSE3.G.1", 0.4, "Which shape is a quadrilateral with 4 equal sides and 4 right angles?", ["Trapezoid", "Rhombus", "Square", "Rectangle"], "Square", "Look for 4 equal sides AND right angles!", "A square has 4 equal sides and 4 right angles.")
        ]
    elif grade == 4:
        math_templates = [
            ("MGSE4.OA.3", 0.5, "A school bus carries 48 students. If there are 6 identical buses, how many total students can ride?", ["240", "288", "300", "320"], "288", "Multiply 48 by 6!", "48 x 6 = (40 x 6) + (8 x 6) = 240 + 48 = 288."),
            ("MGSE4.NF.2", 0.5, "Which fraction is greater: 3/5 or 2/5?", ["3/5", "2/5", "They are equal", "Cannot compare"], "3/5", "When denominators are the same, compare numerators!", "3 is greater than 2, so 3/5 > 2/5."),
            ("MGSE4.NF.3", 0.5, "Solve: 2/7 + 4/7", ["6/14", "6/7", "8/7", "5/7"], "6/7", "Keep denominator 7 and add top numerators 2 + 4!", "2/7 + 4/7 = 6/7."),
            ("MGSE4.MD.3", 0.5, "A field has a length of 12 meters and width of 8 meters. What is its perimeter?", ["96 m", "40 m", "20 m", "48 m"], "40 m", "Perimeter = 2 x (length + width)!", "2 x (12 + 8) = 2 x 20 = 40 meters."),
            ("MGSE4.G.1", 0.5, "What type of angle measures exactly 90 degrees?", ["Acute", "Obtuse", "Right", "Straight"], "Right", "Think of the corner of a square!", "A 90-degree angle is a right angle.")
        ]
    elif grade == 5:
        math_templates = [
            ("MGSE5.NBT.2", 0.6, "What is 3.45 x 100?", ["34.5", "345", "3450", "0.345"], "345", "Move the decimal point 2 places to the right!", "3.45 x 100 = 345."),
            ("MGSE5.NF.1", 0.6, "Solve: 1/2 + 1/3", ["2/5", "5/6", "1/5", "3/6"], "5/6", "Find common denominator 6: 3/6 + 2/6!", "3/6 + 2/6 = 5/6."),
            ("MGSE5.NF.4", 0.6, "What is 3/4 of 20?", ["5", "10", "15", "18"], "15", "Divide 20 by 4 = 5, then multiply by 3!", "20 ÷ 4 = 5, 5 x 3 = 15."),
            ("MGSE5.MD.5", 0.6, "A rectangular box has length 5 cm, width 4 cm, and height 3 cm. What is its volume?", ["60 cu cm", "20 cu cm", "12 cu cm", "48 cu cm"], "60 cu cm", "Volume = length x width x height!", "5 x 4 x 3 = 60 cubic centimeters."),
            ("MGSE5.G.1", 0.6, "In the coordinate plane point (4, 7), which coordinate represents the horizontal distance from origin?", ["4", "7", "11", "3"], "4", "The first number (x-axis) is horizontal!", "In (x, y), x=4 is horizontal distance.")
        ]
    elif grade == 6:
        math_templates = [
            ("MGSE6.RP.1", 0.6, "A recipe uses 3 cups of flour for every 2 cups of sugar. What is the ratio of flour to sugar?", ["2:3", "3:2", "3:5", "2:5"], "3:2", "Put flour count first, then sugar count!", "Ratio of flour (3) to sugar (2) is 3:2."),
            ("MGSE6.NS.3", 0.6, "Evaluate: 14.25 + 6.75", ["20.00", "21.00", "21.50", "20.50"], "21.00", "Line up the decimal points and add!", "14.25 + 6.75 = 21.00."),
            ("MGSE6.EE.2", 0.6, "Evaluate the expression 3x + 5 when x = 4.", ["12", "17", "20", "23"], "17", "Substitute 4 for x: 3(4) + 5!", "3 x 4 = 12, then 12 + 5 = 17."),
            ("MGSE6.EE.7", 0.7, "Solve for y: y - 8 = 15", ["7", "21", "23", "25"], "23", "Add 8 to both sides!", "y = 15 + 8 = 23."),
            ("MGSE6.SP.4", 0.6, "What is the median of the data set: 3, 5, 7, 9, 11?", ["5", "7", "9", "35"], "7", "The median is the middle number when ordered!", "7 is the middle number.")
        ]
    elif grade == 7:
        math_templates = [
            ("MGSE7.RP.2", 0.7, "A car travels 180 miles in 3 hours. What is its unit rate of speed?", ["50 mph", "60 mph", "70 mph", "90 mph"], "60 mph", "Divide total miles by total hours!", "180 ÷ 3 = 60 miles per hour."),
            ("MGSE7.NS.1", 0.7, "Solve: -8 + 15", ["-23", "-7", "7", "23"], "7", "Start at -8 on number line and move right 15!", "-8 + 15 = 7."),
            ("MGSE7.EE.4", 0.7, "Solve the equation: 2x + 6 = 20", ["x = 5", "x = 7", "x = 10", "x = 14"], "x = 7", "Subtract 6 from both sides, then divide by 2!", "2x = 14, so x = 7."),
            ("MGSE7.G.4", 0.7, "What is the circumference of a circle with a diameter of 10 cm? (Use π ≈ 3.14)", ["15.7 cm", "31.4 cm", "78.5 cm", "62.8 cm"], "31.4 cm", "Circumference = π x diameter!", "3.14 x 10 = 31.4 cm."),
            ("MGSE7.SP.1", 0.7, "Which sampling method gives the most representative sample of all students in a school?", ["Surveying only 7th grade athletes", "Selecting every 10th student entering the school", "Asking students in the art club", "Surveying teachers"], "Selecting every 10th student entering the school", "Look for a random, unbiased sample!", "Selecting systematically from all students entering gives an unbiased random sample.")
        ]
    else: # Grade 8
        math_templates = [
            ("MGSE8.EE.1", 0.8, "Simplify: (2^3) x (2^4)", ["2^7", "2^12", "4^7", "4^12"], "2^7", "When multiplying powers with same base, add exponents!", "3 + 4 = 7, so 2^7."),
            ("MGSE8.EE.7", 0.8, "Solve for x: 5x - 3 = 2x + 9", ["x = 2", "x = 3", "x = 4", "x = 6"], "x = 4", "Subtract 2x from both sides, then add 3!", "3x = 12, so x = 4."),
            ("MGSE8.F.1", 0.8, "Which set of ordered pairs represents a function?", ["{(1,2), (1,3), (2,4)}", "{(2,5), (3,5), (4,6)}", "{(3,1), (3,2), (3,3)}", "{(5,0), (5,1), (6,2)}"], "{(2,5), (3,5), (4,6)}", "A function has exactly one output (y) for each input (x)!", "Each x-value (2, 3, 4) maps to only one y-value."),
            ("MGSE8.G.7", 0.8, "Using the Pythagorean theorem (a² + b² = c²), find the hypotenuse length of a right triangle with legs 6 cm and 8 cm.", ["10 cm", "12 cm", "14 cm", "100 cm"], "10 cm", "6² + 8² = 36 + 64 = 100!", "√100 = 10 cm."),
            ("MGSE8.SP.1", 0.8, "On a scatter plot showing study hours vs exam scores, if scores increase as study hours increase, what type of association is shown?", ["Negative", "Positive", "No association", "Non-linear negative"], "Positive", "Both variables go up together!", "When both variables increase together, it is a positive association.")
        ]

    for idx, (std, diff, qtext, opts, ans, hnt, exp) in enumerate(math_templates, start=1):
        questions.append({
            "id": f"{grade}-math-{idx:03d}",
            "grade": grade,
            "gradeBand": band,
            "subject": "math",
            "standard": std,
            "difficulty": diff,
            "text": qtext,
            "choices": opts,
            "answer": ans,
            "hint": hnt,
            "explanation": exp
        })

    # -------------------------------------------------------------
    # 2. SCIENCE (GSE Science Standards)
    # -------------------------------------------------------------
    if grade == 1:
        sci_templates = [
            ("S1E1", 0.2, "Which sky object is seen in the daytime and provides light and heat to Earth?", ["Moon", "Sun", "North Star", "Clouds"], "Sun", "Look up during the day for the bright star!", "The Sun provides Earth with heat and light."),
            ("S1P1", 0.2, "What property of an object describes whether it feels smooth or rough?", ["Color", "Shape", "Texture", "Weight"], "Texture", "Think of how sandpaper vs silk feels!", "Texture describes how a surface feels."),
            ("S1L1", 0.2, "What basic need do animals get by eating food?", ["Energy", "Sunlight", "Soil", "Oxygen only"], "Energy", "Food gives living things fuel!", "Food gives animals energy to live and grow.")
        ]
    elif grade == 2:
        sci_templates = [
            ("S2P1", 0.3, "Which of the following is an example of a solid turning into a liquid when heated?", ["Water freezing to ice", "Ice melting into water", "Water evaporating to steam", "Wood burning"], "Ice melting into water", "Heat adds energy to melt ice!", "Heating ice causes it to melt into liquid water."),
            ("S2L1", 0.3, "What is the correct life cycle order of a butterfly?", ["Egg, Caterpillar, Pupa, Adult", "Pupa, Egg, Adult, Caterpillar", "Adult, Pupa, Caterpillar, Egg", "Caterpillar, Egg, Adult, Pupa"], "Egg, Caterpillar, Pupa, Adult", "It starts as a tiny egg on a leaf!", "Butterflies undergo metamorphosis: Egg -> Caterpillar -> Pupa -> Adult."),
            ("S2E1", 0.3, "Which instrument measures temperature in degrees Fahrenheit or Celsius?", ["Barometer", "Thermometer", "Rain Gauge", "Wind Vane"], "Thermometer", "Thermo means heat!", "A thermometer measures temperature.")
        ]
    elif grade == 3:
        sci_templates = [
            ("S3L1", 0.4, "In which Georgia region would you find black bears, mountain streams, and tall granite mountains?", ["Georgia Coast", "Blue Ridge Mountains", "Piedmont", "Swamp / Marsh"], "Blue Ridge Mountains", "Think of northern Georgia elevation!", "The Blue Ridge region features cool climate and high mountains."),
            ("S3P1", 0.4, "How does heat transfer when you touch an ice cube with your warm hand?", ["Cold moves from ice to hand", "Heat moves from hand to ice", "No heat moves", "Both stay same"], "Heat moves from hand to ice", "Heat always flows from warmer to cooler objects!", "Heat energy transfers from your warmer hand to the colder ice cube."),
            ("S3E1", 0.4, "What soil component is made of decayed plant and animal matter that enriches topsoil?", ["Clay", "Humus", "Sand", "Silt"], "Humus", "It gives topsoil its rich dark color!", "Humus provides vital nutrients to growing plants.")
        ]
    elif grade == 4:
        sci_templates = [
            ("S4E1", 0.5, "Why do stars appear so tiny in the night sky compared to the Sun?", ["They are smaller than Earth", "They are much farther away", "They do not produce light", "They are behind clouds"], "They are much farther away", "Distance makes objects look smaller!", "Stars are huge suns located light-years away from Earth."),
            ("S4P1", 0.5, "Light bouncing off a shiny mirror is an example of what light behavior?", ["Refraction", "Reflection", "Absorption", "Diffraction"], "Reflection", "Think of seeing your reflection!", "Reflection occurs when light waves bounce off a surface."),
            ("S4P2", 0.5, "What causes a guitar string to make a sound when plucked?", ["Vibrations", "Electricity", "Magnetism", "Chemical reaction"], "Vibrations", "Sound is created by fast back-and-forth movement!", "Vibrations push air molecules to create sound waves.")
        ]
    elif grade == 5:
        sci_templates = [
            ("S5P1", 0.6, "Which of the following represents a chemical change?", ["Melting chocolate", "Rusting iron nail", "Shredding paper", "Crushing a can"], "Rusting iron nail", "A new substance with new properties is formed!", "Rusting creates iron oxide, a chemical change."),
            ("S5L1", 0.6, "Which plant organelle carries out photosynthesis using chlorophyll?", ["Nucleus", "Chloroplast", "Cell Membrane", "Vacuole"], "Chloroplast", "It contains green chlorophyll pigment!", "Chloroplasts capture sunlight to produce glucose."),
            ("S5L2", 0.6, "Which microscopic single-celled organism moves using pseudopods ('false feet')?", ["Amoeba", "Paramecium", "Euglena", "Bacteria"], "Amoeba", "Think of a shape-shifting cell!", "Amoebas use pseudopods for movement and feeding.")
        ]
    elif grade == 6:
        sci_templates = [
            ("S6E1", 0.6, "Which planet in our solar system is largest in diameter and mass?", ["Saturn", "Jupiter", "Neptune", "Earth"], "Jupiter", "It is the giant gas planet with the Red Spot!", "Jupiter is the largest planet in our solar system."),
            ("S6E5", 0.6, "What geologic process drives plate tectonics in Earth's mantle?", ["Convection currents", "Conduction", "Radiation", "Solar heat"], "Convection currents", "Hot magma rises and cooler magma sinks!", "Convection currents in the mantle move tectonic plates."),
            ("S6E3", 0.6, "Where is the majority of Earth's liquid freshwater stored?", ["Glaciers and Ice Caps", "Groundwater", "Lakes and Rivers", "Atmosphere"], "Glaciers and Ice Caps", "Most freshwater is frozen at the poles!", "Over 68% of Earth's freshwater is trapped in glaciers.")
        ]
    elif grade == 7:
        sci_templates = [
            ("S7L2", 0.7, "What is the 'control center' of a eukaryotic cell containing genetic DNA?", ["Mitochondria", "Nucleus", "Ribosome", "Golgi Body"], "Nucleus", "It holds the organism's master genetic blueprints!", "The nucleus directs cell activities and stores DNA."),
            ("S7L3", 0.7, "If a pea plant has dominant tall allele (T) and recessive short allele (t), what plant height results from genotype Tt?", ["Short", "Tall", "Medium", "Unknown"], "Tall", "Dominant alleles mask recessive alleles!", "The dominant T allele masks the recessive t allele, resulting in a tall plant."),
            ("S7L4", 0.7, "In an energy pyramid, which organism group occupies the first trophic level?", ["Primary Consumers", "Producers (Plants)", "Secondary Consumers", "Decomposers"], "Producers (Plants)", "They make their own energy from sunlight!", "Producers create biomass at the base of energy pyramids.")
        ]
    else: # Grade 8
        sci_templates = [
            ("S8P1", 0.8, "Subatomic particles with a positive electric charge found in the atomic nucleus are called:", ["Electrons", "Neutrons", "Protons", "Photons"], "Protons", "P for Positive!", "Protons reside in the nucleus with positive charge."),
            ("S8P3", 0.8, "According to Newton's First Law of Motion, an object at rest will remain at rest unless acted upon by:", ["Gravity", "Inertia", "An unbalanced force", "Friction"], "An unbalanced force", "Balanced forces cause no change in motion!", "An unbalanced external force is required to alter velocity."),
            ("S8P4", 0.8, "Electromagnetic waves with the highest frequency and energy on the spectrum are:", ["Radio waves", "Visible light", "Gamma rays", "Microwaves"], "Gamma rays", "They lie at the extreme high-energy end!", "Gamma rays have the shortest wavelengths and highest energy.")
        ]

    for idx, (std, diff, qtext, opts, ans, hnt, exp) in enumerate(sci_templates, start=1):
        questions.append({
            "id": f"{grade}-science-{idx:03d}",
            "grade": grade,
            "gradeBand": band,
            "subject": "science",
            "standard": std,
            "difficulty": diff,
            "text": qtext,
            "choices": opts,
            "answer": ans,
            "hint": hnt,
            "explanation": exp
        })

    # -------------------------------------------------------------
    # 3. READING / ELA (GSE ELA Standards)
    # -------------------------------------------------------------
    if grade in [1, 2]:
        ela_templates = [
            ("ELAGSE1RL1", 0.2 if grade==1 else 0.3, "In a story, the person or animal who takes part in the action is called the:", ["Setting", "Character", "Plot", "Lesson"], "Character", "Think of who the story is about!", "Characters are the individuals in a story."),
            ("ELAGSE2RL3", 0.3, "The time and place where a story happens is known as the:", ["Setting", "Theme", "Conflict", "Resolution"], "Setting", "Where and when does it take place?", "Setting describes the time and location."),
            ("ELAGSE2RI4", 0.3, "What is the synonym (word with similar meaning) of 'happy'?", ["Sad", "Joyful", "Angry", "Tired"], "Joyful", "Find a word that also means feeling glad!", "'Joyful' means happy.")
        ]
    elif grade in [3, 4, 5]:
        ela_templates = [
            ("ELAGSE3RL2", 0.4, "The central moral or lesson that an author wants readers to learn from a fable is the:", ["Theme", "Setting", "Climax", "Stanza"], "Theme", "What big life lesson did the story teach?", "Theme is the underlying moral or central message."),
            ("ELAGSE4RI1", 0.5, "When you make a logical guess about a text using clues and prior knowledge, you are making an:", ["Inference", "Summary", "Antonym", "Exaggeration"], "Inference", "Combine text evidence + what you know!", "An inference is a logical conclusion derived from clues."),
            ("ELAGSE5RL4", 0.6, "What figure of speech compares two things using 'like' or 'as'?", ["Metaphor", "Simile", "Personification", "Hyperbole"], "Simile", "Look for words 'like' or 'as' in comparison!", "Similes compare using 'like' or 'as'.")
        ]
    else: # Grades 6-8
        ela_templates = [
            ("ELAGSE6RL3", 0.6 if grade==6 else 0.7, "The peak point of highest interest or tension in a story plot is the:", ["Exposition", "Rising Action", "Climax", "Resolution"], "Climax", "It is the turning point of the conflict!", "The climax is the peak emotional turning point."),
            ("ELAGSE7RI8", 0.7, "An author's personal bias or position on an issue is called their:", ["Point of View", "Dialogue", "Hyperbole", "Alliteration"], "Point of View", "How does the author view the topic?", "Point of view reflects author perspective and argument."),
            ("ELAGSE8RL4", 0.8, "Giving human qualities to non-human objects (e.g. 'The wind whispered through trees') is:", ["Personification", "Alliteration", "Onomatopoeia", "Irony"], "Personification", "Personifying non-living things!", "Personification attributes human traits to non-humans.")
        ]

    for idx, (std, diff, qtext, opts, ans, hnt, exp) in enumerate(ela_templates, start=1):
        questions.append({
            "id": f"{grade}-reading-{idx:03d}",
            "grade": grade,
            "gradeBand": band,
            "subject": "reading",
            "standard": std,
            "difficulty": diff,
            "text": qtext,
            "choices": opts,
            "answer": ans,
            "hint": hnt,
            "explanation": exp
        })

    # -------------------------------------------------------------
    # 4. HISTORY / SOCIAL STUDIES (Georgia Studies & GSE History)
    # -------------------------------------------------------------
    if grade == 1:
        hist_templates = [
            ("SS1H1", 0.2, "Which American leader was the first President of the United States?", ["Thomas Jefferson", "George Washington", "Abraham Lincoln", "Benjamin Franklin"], "George Washington", "His portrait is on the 1 dollar bill!", "George Washington was the first US President."),
            ("SS1G1", 0.2, "What is the capital city of the United States?", ["Atlanta", "Washington, D.C.", "New York City", "Savannah"], "Washington, D.C.", "It is named after our first president!", "Washington, D.C. is the US capital.")
        ]
    elif grade == 2:
        hist_templates = [
            ("SS2H1", 0.3, "Which founder established the British colony of Georgia in Savannah in 1733?", ["James Oglethorpe", "Tomochichi", "Mary Musgrove", "Sequoyah"], "James Oglethorpe", "He led the 116 colonists on the ship Anne!", "General James Oglethorpe founded Georgia in 1733."),
            ("SS2H1", 0.3, "Which Yamacraw Creek Chief befriended James Oglethorpe and granted land for Savannah?", ["Tomochichi", "Sequoyah", "Alexander McGillivray", "William McIntosh"], "Tomochichi", "He was the leader of the Yamacraw Native Americans!", "Chief Tomochichi gave peaceful permission to settle Savannah."),
            ("SS2H1", 0.3, "Which bilingual interpreter helped James Oglethorpe and Tomochichi communicate peacefully?", ["Mary Musgrove", "Nancy Hart", "Sequoyah", "Pocahontas"], "Mary Musgrove", "She ran a successful trading post in Savannah!", "Mary Musgrove served as primary translator."),
            ("SS2H1", 0.3, "Which Cherokee scholar created the written Cherokee Syllabary alphabet?", ["Sequoyah", "Tomochichi", "John Ross", "Major Ridge"], "Sequoyah", "He enabled his people to read and write in Cherokee!", "Sequoyah developed the 85-character Cherokee syllabary.")
        ]
    elif grade == 3:
        hist_templates = [
            ("SS3H1", 0.4, "Which early Native American culture built large earthen mounds in Georgia for ceremonies and burials?", ["Mississippian", "Inca", "Aztec", "Iroquois"], "Mississippian", "Think of Etowah Mounds and Ocmulgee Mounds!", "Mississippian mound builders created large earthworks in Georgia."),
            ("SS3G1", 0.4, "Which physical feature separates Georgia's Piedmont region from the Coastal Plain?", ["Fall Line", "Appalachian Mountains", "Okefenokee Swamp", "Chattahoochee River"], "Fall Line", "Waterfalls line this geographical drop!", "The Fall Line marks the change from rocky Piedmont to sandy Coastal Plain.")
        ]
    elif grade == 4:
        hist_templates = [
            ("SS4H1", 0.5, "What 1776 historic document declared the 13 American colonies independent from Great Britain?", ["Magna Carta", "Declaration of Independence", "US Constitution", "Bill of Rights"], "Declaration of Independence", "Drafted primarily by Thomas Jefferson on July 4!", "The Declaration of Independence asserted colonial freedom."),
            ("SS4H2", 0.5, "Which three Georgians signed the Declaration of Independence?", ["Button Gwinnett, Lyman Hall, George Walton", "James Oglethorpe, Tomochichi, William Few", "Alexander Stephens, Robert Toombs, Joseph Brown", "Jimmy Carter, Martin Luther King Jr., John Lewis"], "Button Gwinnett, Lyman Hall, George Walton", "Look for Gwinnett, Hall, and Walton!", "Gwinnett, Hall, and Walton signed for Georgia.")
        ]
    elif grade == 5:
        hist_templates = [
            ("SS5H1", 0.6, "What 1863 executive order by President Abraham Lincoln declared slaves in Confederate states free?", ["Emancipation Proclamation", "Gettysburg Address", "13th Amendment", "Missouri Compromise"], "Emancipation Proclamation", "It transformed the Civil War into a fight for human freedom!", "The Emancipation Proclamation freed enslaved people in rebel states."),
            ("SS5H3", 0.6, "What Georgia leader led the Southern Christian Leadership Conference (SCLC) and delivered the 'I Have a Dream' speech?", ["Martin Luther King Jr.", "John Lewis", "Andrew Young", "Maynard Jackson"], "Martin Luther King Jr.", "He won the Nobel Peace Prize for nonviolent civil rights leadership!", "Dr. Martin Luther King Jr. was a world civil rights leader born in Atlanta.")
        ]
    elif grade == 6:
        hist_templates = [
            ("SS6H1", 0.6, "What tragic 1989 event damaged the environment along the coast of Alaska?", ["Exxon Valdez oil spill", "Chernobyl disaster", "Deepwater Horizon", "Dust Bowl"], "Exxon Valdez oil spill", "A giant oil tanker ran aground!", "The Exxon Valdez spilled millions of gallons of crude oil in Prince William Sound.")
        ]
    elif grade == 7:
        hist_templates = [
            ("SS7H1", 0.7, "What ancient trade route connected East Asia with Europe and Southwest Asia for silk and spices?", ["Silk Road", "Trans-Saharan Route", "Royal Road", "Panama Canal"], "Silk Road", "Named after the luxurious fabric woven in China!", "The Silk Road was an ancient overland trade network.")
        ]
    else: # Grade 8 (Georgia Studies Deep Dive SS8H1 - SS8H12)
        hist_templates = [
            ("SS8H1", 0.8, "Which European explorer led the first Spanish expedition through Georgia in 1540 looking for gold?", ["Hernando de Soto", "Christopher Columbus", "Juan Ponce de León", "James Oglethorpe"], "Hernando de Soto", "He brought horses, armor, and diseases to native populations!", "Hernando de Soto explored Georgia in 1540."),
            ("SS8H2", 0.8, "What three economic and social reasons motivated Great Britain to settle Georgia in 1732?", ["Charity, Economics, Defense", "Gold, Glory, God", "Industry, Mining, Trade", "Agriculture, Religion, Shipping"], "Charity, Economics, Defense", "Remember C-E-D: help poor, mercantilism trade, buffer against Spanish Florida!", "Oglethorpe's charter cited Charity, Economics (Mercantilism), and Defense."),
            ("SS8H3", 0.8, "Which Revolutionary War battle in Georgia resulted in a Patriot victory, boosting morale and capturing horses/weapons?", ["Battle of Kettle Creek", "Siege of Savannah", "Battle of Bloody Marsh", "Battle of Chickamauga"], "Battle of Kettle Creek", "Led by Elijah Clarke and Austin Dabney in Wilkes County!", "Battle of Kettle Creek (1779) was a crucial Patriot victory in GA."),
            ("SS8H6", 0.8, "What Civil War battle fought in north Georgia was the second deadliest battle of the war and a major Confederate victory?", ["Battle of Chickamauga", "Battle of Atlanta", "Battle of Kettle Creek", "Siege of Savannah"], "Battle of Chickamauga", "Fought near Chattanooga in September 1863!", "Chickamauga was the largest battle fought in Georgia."),
            ("SS8H7", 0.8, "Which Atlanta leader promoted the concept of the 'New South', encouraging industrialization and northern investment?", ["Henry Grady", "Booker T. Washington", "W.E.B. DuBois", "Tom Watson"], "Henry Grady", "The editor of the Atlanta Constitution newspaper!", "Henry Grady advocated for industrial growth in the New South."),
            ("SS8H11", 0.8, "Which Atlanta mayor helped bring major league sports teams (Braves, Falcons, Hawks) and integrated city government in the 1960s?", ["Ivan Allen Jr.", "William B. Hartsfield", "Maynard Jackson", "Andrew Young"], "Ivan Allen Jr.", "He ordered all 'white' and 'colored' signs removed from City Hall!", "Mayor Ivan Allen Jr. modernized Atlanta and supported civil rights legislation.")
        ]

    for idx, (std, diff, qtext, opts, ans, hnt, exp) in enumerate(hist_templates, start=1):
        if isinstance(opts, tuple):
            opts = list(opts)
        questions.append({
            "id": f"{grade}-history-{idx:03d}",
            "grade": grade,
            "gradeBand": band,
            "subject": "history",
            "standard": std,
            "difficulty": diff,
            "text": qtext,
            "choices": opts,
            "answer": ans,
            "hint": hnt,
            "explanation": exp
        })

    # -------------------------------------------------------------
    # 5. STEM (Applied Engineering & Computational Thinking)
    # -------------------------------------------------------------
    if grade in [1, 2]:
        stem_templates = [
            ("STEM1.1", 0.2 if grade==1 else 0.3, "In computer coding, a step-by-step set of instructions to solve a problem is called an:", ["Algorithm", "Hardware", "Screen", "Battery"], "Algorithm", "Think of a recipe or directions!", "An algorithm is a step-by-step sequence of rules."),
            ("STEM2.1", 0.3, "Which simple machine uses a grooved wheel and rope to lift heavy objects?", ["Pulley", "Lever", "Screw", "Wedge"], "Pulley", "Think of raising a flag on a flagpole!", "A pulley uses a wheel and rope to lift weight easily.")
        ]
    elif grade in [3, 4, 5]:
        stem_templates = [
            ("STEM3.1", 0.4, "In programming, repeating a block of code multiple times until a condition is met is called a:", ["Loop", "Variable", "Bug", "Function"], "Loop", "It loops around and repeats!", "A loop repeats code instructions."),
            ("STEM4.1", 0.5, "In an electrical circuit, what path element is needed to allow electric current to flow continuously?", ["Closed circuit path", "Open circuit path", "Plastic insulator", "Rubber band"], "Closed circuit path", "The loop must be completely closed with no gaps!", "Electricity flows only through unbroken closed circuits."),
            ("STEM5.1", 0.6, "What software process finds and fixes errors or glitches in computer code?", ["Debugging", "Compiling", "Encrypting", "Downloading"], "Debugging", "Removing 'bugs' from the program!", "Debugging is identifying and removing code errors.")
        ]
    else: # Grades 6-8
        stem_templates = [
            ("STEM6.1", 0.6 if grade==6 else 0.7, "In Python programming, what data type stores a sequence of text characters enclosed in quotes?", ["String", "Integer", "Boolean", "Float"], "String", "Text inside 'quotes' or \"quotes\"!", "Strings hold text data in programming."),
            ("STEM7.1", 0.7, "Which logic gate outputs TRUE only when BOTH of its inputs are TRUE?", ["AND gate", "OR gate", "NOT gate", "XOR gate"], "AND gate", "Both input A AND input B must be active!", "An AND gate requires all inputs to be true."),
            ("STEM8.1", 0.8, "In structural engineering, which geometric shape provides the highest structural rigidity and strength under load?", ["Triangle", "Square", "Circle", "Rectangle"], "Triangle", "Trusses on bridges use this shape!", "Triangles distribute forces evenly and do not deform easily.")
        ]

    for idx, (std, diff, qtext, opts, ans, hnt, exp) in enumerate(stem_templates, start=1):
        if isinstance(opts, tuple):
            opts = list(opts)
        questions.append({
            "id": f"{grade}-stem-{idx:03d}",
            "grade": grade,
            "gradeBand": band,
            "subject": "stem",
            "standard": std,
            "difficulty": diff,
            "text": qtext,
            "choices": opts,
            "answer": ans,
            "hint": hnt,
            "explanation": exp
        })

    return questions

def validate_question_deck(questions, filepath):
    required_keys = ["id", "grade", "gradeBand", "subject", "standard", "difficulty", "text", "choices", "answer", "hint", "explanation"]
    errors = []

    for idx, q in enumerate(questions):
        for key in required_keys:
            if key not in q:
                errors.append(f"Item #{idx} missing key '{key}'")
        
        if "choices" in q:
            if not isinstance(q["choices"], list) or len(q["choices"]) != 4:
                errors.append(f"Item #{idx} ({q.get('id')}) 'choices' must be a list of 4 items. Got: {q.get('choices')}")
            
            if "answer" in q and q["answer"] not in q["choices"]:
                errors.append(f"Item #{idx} ({q.get('id')}) 'answer' '{q.get('answer')}' not found in choices {q.get('choices')}")

        if "difficulty" in q:
            if not isinstance(q["difficulty"], (int, float)) or not (0.0 <= q["difficulty"] <= 1.0):
                errors.append(f"Item #{idx} ({q.get('id')}) 'difficulty' must be float between 0.0 and 1.0. Got: {q.get('difficulty')}")

    if errors:
        print(f"❌ Validation FAILED for {filepath}:")
        for err in errors[:10]:
            print(f"   - {err}")
        raise ValueError(f"Schema validation failed for {filepath}")
    else:
        print(f"✅ Schema Validation PASSED for {filepath} ({len(questions)} items)")

def main():
    print("🚀 Starting Georgia Standards Curriculum Batch Generation...")
    
    total_generated = 0
    for grade in range(1, 9):
        questions = generate_grade_questions(grade)
        band_dir = ELEM_DIR if grade <= 5 else MID_DIR
        out_file = os.path.join(band_dir, f"grade{grade}.json")

        validate_question_deck(questions, out_file)

        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(questions, f, indent=2, ensure_ascii=False)

        total_generated += len(questions)

    print(f"✨ Successfully generated and validated {total_generated} Georgia Standard questions across Grades 1-8!")

if __name__ == "__main__":
    main()
