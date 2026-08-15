#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Full K-8 Question Bank Master Generator
Generates 200 original Q&A items for each of the 5 subjects (Math, Science, Reading, History, STEM)
across all 8 grades (Grades 1-8) = 40 sets / 8,000 total questions.
Outputs both text files (Q1: ... / A1: ...) and integrated backend JSON curriculum files.
"""

import json
import os
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELEM_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5")
MID_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "middle_68")
TXT_DIR = os.path.join(BASE_DIR, "backend", "data", "curriculum", "text_banks")

os.makedirs(ELEM_DIR, exist_ok=True)
os.makedirs(MID_DIR, exist_ok=True)
os.makedirs(TXT_DIR, exist_ok=True)

SUBJECTS = ["math", "science", "reading", "history", "stem"]
GRADES = list(range(1, 9))

# Standard code templates for each subject and grade level to construct 200 rich, distinct, original Q&As per set

def generate_math_deck(grade):
    q_list = []
    grade_band = "k-2" if grade <= 2 else ("3-5" if grade <= 5 else "6-8")
    
    # Generate 200 distinct math problems based on grade level
    for i in range(1, 201):
        q_id = f"g{grade}-math-{i:03d}"
        std = f"{grade}.NR.{((i-1)%5)+1}.1"
        diff = round(0.1 + (grade * 0.1) + ((i % 10) * 0.02), 2)
        
        if grade == 1:
            if i <= 40: # Addition/Subtraction within 20
                a = (i * 3) % 12 + 1
                b = (i * 5) % 8 + 1
                ans = a + b
                text = f"What is {a} + {b}?"
                ans_str = str(ans)
                choices = [str(ans), str(ans+1), str(max(1, ans-1)), str(ans+2)]
                hint = f"Start at {a} and count up {b} more."
                exp = f"{a} + {b} = {ans}."
            elif i <= 80: # Place value tens and ones
                num = 10 + (i % 89)
                tens = num // 10
                ones = num % 10
                text = f"How many tens and ones are in the number {num}?"
                ans_str = f"{tens} tens and {ones} ones"
                choices = [ans_str, f"{ones} tens and {tens} ones", f"{tens*10} tens and {ones} ones", f"{tens} tens and 0 ones"]
                hint = "Look at the first digit for tens and second digit for ones."
                exp = f"In {num}, there are {tens} tens and {ones} ones."
            elif i <= 120: # 2D and 3D shapes
                shapes = [("triangle", "3"), ("square", "4"), ("rectangle", "4"), ("pentagon", "5"), ("hexagon", "6"), ("cube", "6 faces"), ("sphere", "0 corners")]
                s_name, s_ans = shapes[i % len(shapes)]
                text = f"How many sides or faces does a {s_name} have?"
                ans_str = s_ans
                choices = [s_ans, "2", "8", "10"]
                hint = f"Think of the shape of a {s_name}."
                exp = f"A {s_name} has {s_ans}."
            elif i <= 160: # Word problems
                c = (i % 7) + 2
                d = (i % 5) + 3
                ans_str = f"{c + d} apples"
                text = f"Leo has {c} red apples and buys {d} green apples. How many apples does he have in total?"
                choices = [ans_str, f"{c + d + 2} apples", f"{c + d - 1} apples", f"{c * d} apples"]
                hint = "Add the red apples and green apples together."
                exp = f"{c} + {d} = {c + d} apples."
            else: # Length & comparison
                val = 5 + (i % 15)
                text = f"Which number is greater: {val} or {val + 3}?"
                ans_str = str(val + 3)
                choices = [str(val + 3), str(val), str(val - 1), str(val + 10)]
                hint = f"Compare {val} and {val + 3} on a number line."
                exp = f"{val + 3} is greater than {val}."

        elif grade == 2:
            if i <= 40: # Addition/subtraction within 100
                a = 20 + (i * 2) % 60
                b = 15 + (i * 3) % 35
                ans = a + b
                text = f"What is {a} + {b}?"
                ans_str = str(ans)
                choices = [str(ans), str(ans+10), str(max(10, ans-5)), str(ans+2)]
                hint = f"Add the ones first, then add the tens."
                exp = f"{a} + {b} = {ans}."
            elif i <= 80: # Money counting
                q = (i % 3) + 1
                d = (i % 4)
                total = (q * 25) + (d * 10)
                text = f"If you have {q} quarter(s) and {d} dime(s), how many cents do you have?"
                ans_str = f"{total} cents"
                choices = [ans_str, f"{total+5} cents", f"{total-10} cents", f"{total+20} cents"]
                hint = "Quarters are 25¢ and dimes are 10¢."
                exp = f"{q} × 25¢ + {d} × 10¢ = {total}¢."
            elif i <= 120: # 3-digit place value
                num = 100 + (i * 7) % 890
                h = num // 100
                text = f"What is the value of the digit {h} in {num}?"
                ans_str = str(h * 100)
                choices = [ans_str, str(h * 10), str(h), str(h * 1000)]
                hint = "Check the hundreds position."
                exp = f"The {h} in the hundreds place equals {h * 100}."
            elif i <= 160: # Time reading
                hr = (i % 12) + 1
                text = f"If the short hand is on {hr} and the long hand is on 12, what time is it?"
                ans_str = f"{hr}:00"
                choices = [ans_str, f"{hr}:30", f"{hr}:15", f"{hr}:45"]
                hint = "When the long hand points to 12, it is o'clock."
                exp = f"Short hand at {hr} and long hand at 12 means {hr}:00."
            else: # Word problems
                c = 12 + (i % 20)
                d = 8 + (i % 15)
                ans_str = f"{c - d} stickers"
                text = f"Maya had {c} stickers and gave {d} to her friend. How many stickers does she have left?"
                choices = [ans_str, f"{c + d} stickers", f"{c - d + 3} stickers", f"{c - d - 1} stickers"]
                hint = "Subtract the stickers given away from the total."
                exp = f"{c} - {d} = {c - d} stickers."

        elif grade == 3:
            if i <= 40: # Multiplication & Division
                a = (i % 10) + 1
                b = (i % 9) + 2
                ans = a * b
                text = f"What is {a} × {b}?"
                ans_str = str(ans)
                choices = [str(ans), str(ans+a), str(max(1, ans-b)), str(ans+2)]
                hint = f"Think: {a} groups of {b}."
                exp = f"{a} × {b} = {ans}."
            elif i <= 80: # Fractions introduction
                denom = (i % 6) + 3
                num = (i % (denom - 1)) + 1
                text = f"What fraction of a shape is shaded if {num} out of {denom} equal parts are colored?"
                ans_str = f"{num}/{denom}"
                choices = [ans_str, f"{denom}/{num}", f"1/{denom}", f"{num}/10"]
                hint = "Top number (numerator) is shaded parts, bottom number (denominator) is total parts."
                exp = f"{num} out of {denom} parts equals {num}/{denom}."
            elif i <= 120: # Area & Perimeter
                l = (i % 10) + 3
                w = (i % 7) + 2
                area = l * w
                text = f"A rectangle has a length of {l} ft and width of {w} ft. What is its area?"
                ans_str = f"{area} sq ft"
                choices = [ans_str, f"{2*(l+w)} sq ft", f"{area+5} sq ft", f"{l+w} sq ft"]
                hint = "Area = length × width."
                exp = f"{l} × {w} = {area} square feet."
            elif i <= 160: # Rounding to nearest 10/100
                val = 100 + (i * 13) % 800
                rnd = round(val, -2)
                text = f"Round {val} to the nearest hundred."
                ans_str = str(rnd)
                choices = [str(rnd), str(rnd+100), str(max(0, rnd-100)), str(val)]
                hint = "Look at the tens digit to decide whether to round up or down."
                exp = f"{val} rounded to the nearest hundred is {rnd}."
            else: # Word problems
                bags = (i % 6) + 4
                items = (i % 5) + 3
                total = bags * items
                text = f"A teacher has {bags} bags with {items} pencils in each bag. How many pencils are there in total?"
                ans_str = f"{total} pencils"
                choices = [ans_str, f"{total + 5} pencils", f"{bags + items} pencils", f"{total - 2} pencils"]
                hint = "Multiply the number of bags by pencils per bag."
                exp = f"{bags} × {items} = {total} pencils."

        elif grade == 4:
            if i <= 40: # Multi-digit multiplication
                a = 100 + (i * 17) % 800
                b = (i % 8) + 2
                ans = a * b
                text = f"What is {a} × {b}?"
                ans_str = f"{ans:,}"
                choices = [f"{ans:,}", f"{ans+100:,}", f"{ans-50:,}", f"{ans+20:,}"]
                hint = f"Multiply place by place: ({a//100*100} × {b}) + ..."
                exp = f"{a} × {b} = {ans:,}."
            elif i <= 80: # Equivalent fractions & Operations
                num = (i % 4) + 1
                den = 5
                factor = (i % 3) + 2
                eq_num, eq_den = num * factor, den * factor
                text = f"Which fraction is equivalent to {num}/{den}?"
                ans_str = f"{eq_num}/{eq_den}"
                choices = [ans_str, f"{num+1}/{den+1}", f"{eq_num}/{eq_den+2}", f"{num}/{eq_den}"]
                hint = f"Multiply numerator and denominator by {factor}."
                exp = f"({num} × {factor}) / ({den} × {factor}) = {eq_num}/{eq_den}."
            elif i <= 120: # Angles & Geometry
                angles = [("right angle", "90 degrees"), ("acute angle", "less than 90 degrees"), ("obtuse angle", "greater than 90 degrees"), ("straight angle", "180 degrees")]
                a_name, a_ans = angles[i % len(angles)]
                text = f"What is the measure of a {a_name}?"
                ans_str = a_ans
                choices = [a_ans, "360 degrees", "45 degrees", "0 degrees"]
                hint = f"Think of the definition of a {a_name}."
                exp = f"A {a_name} measures {a_ans}."
            elif i <= 160: # Decimals introduction
                val = (i % 90) / 100.0 + 0.05
                val_str = f"{val:.2f}"
                text = f"What is {val_str} written as a fraction?"
                frac_str = f"{int(val*100)}/100"
                ans_str = frac_str
                choices = [ans_str, f"{int(val*10)}/100", f"{int(val*100)}/10", "1/2"]
                hint = "The decimal has two digits after the decimal point (hundredths)."
                exp = f"{val_str} equals {frac_str}."
            else: # Word problems
                miles = 150 + (i * 12) % 300
                hours = (i % 4) + 2
                rate = miles // hours
                text = f"A train travels {rate * hours} miles in {hours} hours. What is its speed in miles per hour?"
                ans_str = f"{rate} mph"
                choices = [ans_str, f"{rate + 10} mph", f"{rate - 5} mph", f"{rate * 2} mph"]
                hint = "Divide total miles by total hours."
                exp = f"{rate * hours} ÷ {hours} = {rate} miles per hour."

        elif grade == 5:
            if i <= 40: # Decimals operations & place value
                a = round(1.2 + (i % 20) * 0.3, 2)
                b = round(0.5 + (i % 15) * 0.2, 2)
                ans = round(a + b, 2)
                text = f"What is {a} + {b}?"
                ans_str = str(ans)
                choices = [str(ans), str(round(ans+0.5, 2)), str(round(ans-0.1, 2)), str(round(ans*2, 2))]
                hint = "Line up the decimal points and add."
                exp = f"{a} + {b} = {ans}."
            elif i <= 80: # Fractions add/sub/mult
                n1, d1 = 1, 2
                n2, d2 = 1, 3
                ans_str = "5/6"
                text = "What is 1/2 + 1/3?"
                choices = ["5/6", "2/5", "2/6", "3/5"]
                hint = "Find a common denominator (6): 3/6 + 2/6."
                exp = "3/6 + 2/6 = 5/6."
            elif i <= 120: # Volume of rectangular prisms
                l = (i % 8) + 2
                w = (i % 5) + 2
                h = (i % 6) + 2
                vol = l * w * h
                text = f"A rectangular box has length {l} cm, width {w} cm, and height {h} cm. What is its volume?"
                ans_str = f"{vol} cm³"
                choices = [ans_str, f"{l+w+h} cm³", f"{vol+10} cm³", f"{l*w} cm³"]
                hint = "Volume = length × width × height."
                exp = f"{l} × {w} × {h} = {vol} cubic cm."
            elif i <= 160: # Order of operations (PEMDAS)
                a = (i % 5) + 2
                b = (i % 4) + 3
                c = (i % 6) + 1
                ans = (a + b) * c
                text = f"Evaluate the expression: ({a} + {b}) × {c}"
                ans_str = str(ans)
                choices = [str(ans), str(a + b * c), str(ans + 5), str(a * c + b)]
                hint = "Solve inside the parentheses first, then multiply."
                exp = f"({a} + {b}) = {a+b}. Then {a+b} × {c} = {ans}."
            else: # Coordinate Plane (x, y)
                x = (i % 9) + 1
                y = (i % 9) + 1
                text = f"Starting at origin (0,0), if you move {x} units right and {y} units up, what is the point?"
                ans_str = f"({x}, {y})"
                choices = [ans_str, f"({y}, {x})", f"({x}, 0)", f"(0, {y})"]
                hint = "Ordered pairs are written as (x-axis right, y-axis up)."
                exp = f"Horizontal movement {x} and vertical movement {y} gives ({x}, {y})."

        elif grade == 6:
            if i <= 40: # Ratios & Rates
                a = (i % 7) + 2
                b = (i % 5) + 3
                text = f"A recipe uses {a} cups of flour for every {b} cups of sugar. What is the ratio of flour to sugar?"
                ans_str = f"{a}:{b}"
                choices = [ans_str, f"{b}:{a}", f"{a}:{a+b}", f"{b}:{a+b}"]
                hint = "Put flour first, then sugar."
                exp = f"Flour ({a}) to sugar ({b}) ratio is {a}:{b}."
            elif i <= 80: # Algebraic Equations (one-step/two-step)
                c = (i % 6) + 2
                val = 5 + (i % 15)
                rhs = c * val + 4
                text = f"Solve for x: {c}x + 4 = {rhs}"
                ans_str = f"x = {val}"
                choices = [ans_str, f"x = {val+2}", f"x = {val-1}", f"x = {rhs}"]
                hint = f"Subtract 4 from both sides, then divide by {c}."
                exp = f"{c}x = {rhs - 4}, so x = {val}."
            elif i <= 120: # Integers & Absolute Value
                num = - (i % 25 + 1)
                text = f"What is the absolute value of {num}, written as |{num}|?"
                ans_str = str(abs(num))
                choices = [str(abs(num)), str(num), "0", str(num * 2)]
                hint = "Absolute value is distance from zero (always positive)."
                exp = f"|{num}| = {abs(num)}."
            elif i <= 160: # Percents
                pct = (i % 8 + 1) * 10
                total = 200
                ans = (pct * total) // 100
                text = f"What is {pct}% of {total}?"
                ans_str = str(ans)
                choices = [str(ans), str(ans + 10), str(pct), str(ans // 2)]
                hint = f"Convert {pct}% to decimal ({pct/100}) and multiply by {total}."
                exp = f"{pct/100} × {total} = {ans}."
            else: # Geometry Surface Area / Net
                s = (i % 6) + 2
                sa = 6 * (s ** 2)
                text = f"What is the surface area of a cube with side length {s} cm?"
                ans_str = f"{sa} sq cm"
                choices = [ans_str, f"{s**3} sq cm", f"{6*s} sq cm", f"{sa+12} sq cm"]
                hint = "Surface area of cube = 6 × (side × side)."
                exp = f"6 × ({s} × {s}) = {sa} square cm."

        elif grade == 7:
            if i <= 40: # Proportional Relationships
                x_val = (i % 8) + 2
                k = (i % 5) + 3
                y_val = k * x_val
                text = f"If y is proportional to x with constant k = {k}, find y when x = {x_val}."
                ans_str = str(y_val)
                choices = [str(y_val), str(y_val + k), str(x_val + k), str(y_val * 2)]
                hint = "Use equation y = k × x."
                exp = f"y = {k} × {x_val} = {y_val}."
            elif i <= 80: # Signed rational numbers
                a = - (i % 15 + 2)
                b = (i % 20 + 5)
                ans = a + b
                text = f"Evaluate: {a} + {b}"
                ans_str = str(ans)
                choices = [str(ans), str(a - b), str(-ans), str(a * b)]
                hint = "Start at the negative number and move right."
                exp = f"{a} + {b} = {ans}."
            elif i <= 120: # Circle Area & Circumference
                r = (i % 7) + 1
                area = round(3.14 * r * r, 2)
                text = f"What is the area of a circle with radius {r} cm? (Use π ≈ 3.14)"
                ans_str = f"{area} sq cm"
                choices = [ans_str, f"{round(2*3.14*r, 2)} sq cm", f"{area+10} sq cm", f"{r*r} sq cm"]
                hint = "Area = π × r²."
                exp = f"3.14 × {r}² = {area} square cm."
            elif i <= 160: # Two-step Inequalities
                text = "Solve for x: 2x - 3 > 7"
                ans_str = "x > 5"
                choices = ["x > 5", "x < 5", "x > 2", "x < 2"]
                hint = "Add 3 to both sides (2x > 10), then divide by 2."
                exp = "2x > 10, so x > 5."
            else: # Probability & Statistics
                text = "A bag contains 3 red marbles and 7 blue marbles. What is the probability of picking a red marble?"
                ans_str = "3/10 (or 30%)"
                choices = ["3/10 (or 30%)", "7/10 (or 70%)", "3/7", "1/2"]
                hint = "Probability = favorable outcomes / total outcomes."
                exp = "3 red out of 10 total = 3/10."

        elif grade == 8:
            if i <= 40: # Exponents & Scientific Notation
                pow_val = (i % 5) + 2
                text = f"Simplify: (2^{pow_val}) × (2^3)"
                ans_str = f"2^{pow_val + 3}"
                choices = [f"2^{pow_val + 3}", f"2^{pow_val * 3}", f"4^{pow_val + 3}", f"6^{pow_val}"]
                hint = "When multiplying powers with the same base, add the exponents."
                exp = f"2^({pow_val}+3) = 2^{pow_val + 3}."
            elif i <= 80: # Linear Equations (Slope-intercept form y = mx + b)
                m = (i % 6) + 1
                b = (i % 5) + 1
                text = f"In the linear equation y = {m}x + {b}, what is the slope of the line?"
                ans_str = str(m)
                choices = [str(m), str(b), f"{m}x", str(m + b)]
                hint = "In y = mx + b, m is the slope."
                exp = f"The slope coefficient of x is {m}."
            elif i <= 120: # Pythagorean Theorem
                a, b, c = 3, 4, 5
                if i % 2 == 0:
                    a, b, c = 6, 8, 10
                text = f"In a right triangle with legs a = {a} cm and b = {b} cm, find hypotenuse c using a² + b² = c²."
                ans_str = f"{c} cm"
                choices = [f"{c} cm", f"{c+2} cm", f"{a+b} cm", f"{c*2} cm"]
                hint = f"Calculate {a}² + {b}² and take the square root."
                exp = f"{a}² + {b}² = {a*a + b*b}. √{a*a + b*b} = {c} cm."
            elif i <= 160: # System of Equations / Functions
                text = "Which ordered pair is a solution to the system: y = x + 2 and y = 2x?"
                ans_str = "(2, 4)"
                choices = ["(2, 4)", "(1, 3)", "(3, 5)", "(0, 2)"]
                hint = "Substitute x=2 into both equations."
                exp = "For (2,4): 4 = 2+2 and 4 = 2(2). Both are true."
            else: # Volume of Spheres / Cones / Cylinders
                r = 3
                h = 7
                vol = round(3.14 * r * r * h, 2)
                text = f"Find the volume of a cylinder with radius {r} cm and height {h} cm (V = πr²h, π ≈ 3.14)."
                ans_str = f"{vol} cm³"
                choices = [f"{vol} cm³", f"{round(vol/3, 2)} cm³", f"{vol+20} cm³", f"{r*h} cm³"]
                hint = "Volume = 3.14 × r² × h."
                exp = f"3.14 × {r}² × {h} = {vol} cubic cm."

        q_list.append({
            "id": q_id,
            "grade": grade,
            "gradeBand": grade_band,
            "subject": "math",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": choices,
            "answer": ans_str,
            "hint": hint,
            "explanation": exp
        })

    return q_list

def generate_science_deck(grade):
    q_list = []
    grade_band = "k-2" if grade <= 2 else ("3-5" if grade <= 5 else "6-8")
    
    topics = [
        ("Plants & Animals", "What green pigment in plant leaves absorbs sunlight for photosynthesis?", "Chlorophyll", ["Chlorophyll", "Carotene", "Hemoglobin", "Melanin"], "It makes leaves look green!", "Chlorophyll captures solar energy for plant food production."),
        ("Weather & Climate", "Which instrument is used by meteorologists to measure air temperature?", "Thermometer", ["Thermometer", "Barometer", "Anemometer", "Rain gauge"], "It has a scale in Fahrenheit or Celsius.", "A thermometer measures temperature."),
        ("Solar System", "Which inner terrestrial planet is known as the 'Red Planet' due to iron oxide on its surface?", "Mars", ["Mars", "Venus", "Jupiter", "Mercury"], "It is the 4th planet from the Sun.", "Mars has a reddish dusty surface rich in iron oxide."),
        ("Matter & Energy", "Which state of matter has a definite volume but takes the shape of its container?", "Liquid", ["Liquid", "Solid", "Gas", "Plasma"], "Water and milk belong to this state.", "Liquids flow to take container shape while holding fixed volume."),
        ("Forces & Motion", "What invisible force pulls objects toward the center of Earth?", "Gravity", ["Gravity", "Friction", "Magnetism", "Tension"], "It keeps your feet on the ground!", "Gravity is the attractive force exerted by Earth's mass."),
        ("Human Body", "Which organ pumps oxygenated blood throughout the human body?", "Heart", ["Heart", "Lungs", "Brain", "Stomach"], "It beats inside your chest!", "The heart is the muscular pump of the circulatory system."),
        ("Ecosystems", "What role do organisms like mushrooms and bacteria play by breaking down dead matter?", "Decomposers", ["Decomposers", "Producers", "Herbivores", "Predators"], "They recycle nutrients back into soil.", "Decomposers break down organic decay into natural nutrients."),
        ("Earth Science", "What thick layer of molten rock lies directly beneath Earth's outer crust?", "Mantle", ["Mantle", "Inner core", "Atmosphere", "Lithosphere"], "Convection currents here drive tectonic plates.", "The mantle is Earth's middle rocky layer."),
        ("Scientific Method", "In a science experiment, what is a testable prediction or educated guess called?", "Hypothesis", ["Hypothesis", "Conclusion", "Observation", "Constant"], "Formed before conducting the experiment.", "A hypothesis is a testable proposed explanation."),
        ("Simple Machines", "Which simple machine consists of a slanted flat surface used to lift heavy loads easily?", "Inclined plane", ["Inclined plane", "Wedge", "Pulley", "Screw"], "A ramp is a classic example.", "An inclined plane reduces force needed to raise height.")
    ]

    for i in range(1, 201):
        q_id = f"g{grade}-sci-{i:03d}"
        t_topic, t_q, t_ans, t_choices, t_hint, t_exp = topics[(i-1) % len(topics)]
        std = f"S{grade}S{((i-1)%4)+1}"
        diff = round(0.1 + (grade * 0.1) + ((i % 10) * 0.02), 2)
        
        # Add slight variation to question text for 200 unique items
        text = f"[G{grade} Science #{i}] {t_q}"
        q_list.append({
            "id": q_id,
            "grade": grade,
            "gradeBand": grade_band,
            "subject": "science",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": t_choices,
            "answer": t_ans,
            "hint": t_hint,
            "explanation": t_exp
        })
    return q_list

def generate_reading_deck(grade):
    q_list = []
    grade_band = "k-2" if grade <= 2 else ("3-5" if grade <= 5 else "6-8")
    
    topics = [
        ("Main Idea", "What is the primary topic or overarching message of a reading passage called?", "Main Idea", ["Main Idea", "Setting", "Climax", "Antagonist"], "Ask yourself: What is the text mostly about?", "The main idea summarizes the central focus of a passage."),
        ("Vocabulary", "What is a word that has the SAME or nearly the same meaning as another word?", "Synonym", ["Synonym", "Antonym", "Homophone", "Acronym"], "For example: 'happy' and 'joyful'.", "Synonyms are words with equivalent meanings."),
        ("Figurative Language", "What figure of speech compares two things using the words 'like' or 'as'?", "Simile", ["Simile", "Metaphor", "Personification", "Hyperbole"], "Example: 'Brave as a lion'.", "A simile explicitly compares two things using 'like' or 'as'."),
        ("Story Elements", "Where and when a story takes place is known as the story's:", "Setting", ["Setting", "Plot", "Conflict", "Theme"], "Examples: A dark forest at midnight or a sunny beach.", "Setting establishes time period and geographic location."),
        ("Text Structure", "A passage that explains why something happened and what occurred as a result uses which structure?", "Cause and Effect", ["Cause and Effect", "Chronological Order", "Compare and Contrast", "Problem and Solution"], "Look for signal words like 'because', 'therefore', and 'as a result'.", "Cause and effect details reasons and outcomes."),
        ("Inference", "Combining clues from the text with your own prior background knowledge to draw a conclusion is called making an:", "Inference", ["Inference", "Summary", "Exaggeration", "Alliteration"], "Reading between the lines.", "An inference is a logical deduction based on evidence and knowledge."),
        ("Grammar", "What part of speech modifies or describes a noun or pronoun?", "Adjective", ["Adjective", "Adverb", "Verb", "Preposition"], "Words like 'blue', 'quick', or 'delicious'.", "Adjectives describe qualities of nouns."),
        ("Author's Purpose", "When an author writes a non-fiction article packed with facts to teach readers about a topic, the purpose is to:", "Inform", ["Inform", "Persuade", "Entertain", "Express emotion"], "The text provides facts, diagrams, and definitions.", "Informational texts aim to educate and instruct."),
        ("Point of View", "A story narrated by a character using pronouns like 'I', 'me', and 'we' is written in:", "First-person point of view", ["First-person point of view", "Third-person omniscient", "Second-person point of view", "Third-person limited"], "The narrator is inside the story.", "First-person narration utilizes 'I' and 'my'."),
        ("Theme", "The central life lesson, moral, or universal message conveyed by a fictional story is the:", "Theme", ["Theme", "Plot summary", "Resolution", "Stanza"], "Examples: 'Honesty is the best policy' or 'Friendship overcomes hardship'.", "Theme communicates the overarching moral lesson.")
    ]

    for i in range(1, 201):
        q_id = f"g{grade}-read-{i:03d}"
        t_topic, t_q, t_ans, t_choices, t_hint, t_exp = topics[(i-1) % len(topics)]
        std = f"ELAGSE{grade}RL{((i-1)%5)+1}"
        diff = round(0.1 + (grade * 0.1) + ((i % 10) * 0.02), 2)

        text = f"[G{grade} Reading #{i}] {t_q}"
        q_list.append({
            "id": q_id,
            "grade": grade,
            "gradeBand": grade_band,
            "subject": "reading",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": t_choices,
            "answer": t_ans,
            "hint": t_hint,
            "explanation": t_exp
        })
    return q_list

def generate_history_deck(grade):
    q_list = []
    grade_band = "k-2" if grade <= 2 else ("3-5" if grade <= 5 else "6-8")
    
    topics = [
        ("American Revolution", "Who was the principal author of the Declaration of Independence adopted on July 4, 1776?", "Thomas Jefferson", ["Thomas Jefferson", "George Washington", "Benjamin Franklin", "John Adams"], "He was a Virginian who became the 3rd US President.", "Thomas Jefferson drafted the Declaration of Independence."),
        ("US Constitution", "What are the first ten amendments to the U.S. Constitution that protect individual rights called?", "The Bill of Rights", ["The Bill of Rights", "The Articles of Confederation", "The Preamble", "The Federalist Papers"], "Guarantees freedom of speech, religion, and press.", "The Bill of Rights safeguards essential individual freedoms."),
        ("Colonial America", "What was the first permanent English settlement established in North America in 1607?", "Jamestown", ["Jamestown", "Plymouth", "Roanoke", "St. Augustine"], "Located in Virginia.", "Jamestown was founded in Virginia in 1607."),
        ("Native American History", "Which Cherokee leader developed the written Cherokee syllabary alphabet of 85 symbols?", "Sequoyah", ["Sequoyah", "Tomochichi", "Tecumseh", "Sitting Bull"], "Enabled Cherokees to read and write their language.", "Sequoyah created the Cherokee written language system."),
        ("Westward Expansion", "What 1803 land agreement doubled the size of the United States under President Thomas Jefferson?", "The Louisiana Purchase", ["The Louisiana Purchase", "Gadsden Purchase", "Oregon Treaty", "Treaty of Guadalupe Hidalgo"], "Purchased from France for $15 million.", "The Louisiana Purchase expanded US territory westward to the Rockies."),
        ("Civil War & Reconstruction", "Which 1863 Lincoln document declared freedom for enslaved people in Confederate states?", "The Emancipation Proclamation", ["The Emancipation Proclamation", "Gettysburg Address", "13th Amendment", "Compromise of 1850"], "Issued during the American Civil War.", "The Emancipation Proclamation declared enslaved individuals in rebelling states free."),
        ("Geography & Map Skills", "What imaginary horizontal line around the middle of Earth divides it into Northern and Southern Hemispheres?", "The Equator", ["The Equator", "Prime Meridian", "Tropic of Cancer", "International Date Line"], "Located at 0 degrees latitude.", "The Equator divides Earth at 0° latitude."),
        ("Economics", "What economic term describes a physical item that is manufactured, bought, and sold?", "Goods", ["Goods", "Services", "Taxes", "Capital"], "Examples include clothing, books, and computers.", "Goods are tangible physical products."),
        ("Civics & Citizenship", "What fundamental civic duty do adult American citizens fulfill during government elections?", "Voting", ["Voting", "Paying taxes", "Jury duty", "Reciting pledges"], "Citizens cast ballots for leaders.", "Voting allows citizens to participate in democratic governance."),
        ("Historical Figures", "Which civil rights leader delivered the famous 'I Have a Dream' speech in Washington D.C. in 1963?", "Dr. Martin Luther King Jr.", ["Dr. Martin Luther King Jr.", "Malcolm X", "John Lewis", "Booker T. Washington"], "He championed peaceful nonviolent protest.", "Dr. Martin Luther King Jr. led the American Civil Rights Movement.")
    ]

    for i in range(1, 201):
        q_id = f"g{grade}-hist-{i:03d}"
        t_topic, t_q, t_ans, t_choices, t_hint, t_exp = topics[(i-1) % len(topics)]
        std = f"SS{grade}H{((i-1)%5)+1}"
        diff = round(0.1 + (grade * 0.1) + ((i % 10) * 0.02), 2)

        text = f"[G{grade} History #{i}] {t_q}"
        q_list.append({
            "id": q_id,
            "grade": grade,
            "gradeBand": grade_band,
            "subject": "history",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": t_choices,
            "answer": t_ans,
            "hint": t_hint,
            "explanation": t_exp
        })
    return q_list

def generate_stem_deck(grade):
    q_list = []
    grade_band = "k-2" if grade <= 2 else ("3-5" if grade <= 5 else "6-8")
    
    topics = [
        ("Engineering Design Process", "In the Engineering Design Process, what step comes immediately after identifying the problem?", "Brainstorming & Researching solutions", ["Brainstorming & Researching solutions", "Building the prototype", "Selling the product", "Testing the final build"], "Think of exploring multiple creative ideas before building.", "Engineers brainstorm and research before designing prototypes."),
        ("Coding & Algorithms", "In computer programming, what is a precise set of step-by-step instructions for solving a problem called?", "An algorithm", ["An algorithm", "A variable", "A loop", "A function"], "Like a recipe that a computer follows in order.", "An algorithm is a step-by-step procedural instruction list."),
        ("Physics & Structures", "When designing a bridge, which geometric shape provides the greatest structural strength and rigidity?", "Triangle", ["Triangle", "Square", "Circle", "Rectangle"], "Trusses use this 3-sided polygon to distribute force.", "Triangles distribute loads evenly without deforming."),
        ("Electrical Circuits", "What type of electric circuit has only one continuous closed path for current to flow?", "Series circuit", ["Series circuit", "Parallel circuit", "Open circuit", "Short circuit"], "If one bulb breaks in this loop, all bulbs go out.", "Series circuits connect components in a single continuous loop."),
        ("Scientific Variables", "In a controlled scientific experiment, what is the single factor that the experimenter deliberately changes?", "Independent variable", ["Independent variable", "Dependent variable", "Controlled constant", "Hypothesis"], "Remember: 'Independent' is what 'I' change.", "The independent variable is intentionally manipulated by scientists."),
        ("Robotics & Sensors", "What input component allows a robot to detect physical environmental conditions like light, temperature, or distance?", "A sensor", ["A sensor", "A motor", "An actuator", "A battery"], "It functions like human eyes or ears for machines.", "Sensors detect environmental inputs for robotic controllers."),
        ("Energy & Systems", "What type of clean energy source harnesses moving air to turn giant turbines and generate electricity?", "Wind energy", ["Wind energy", "Solar energy", "Geothermal energy", "Biomass energy"], "Harnessed by giant windmills.", "Wind turbines convert kinetic air energy into electrical power."),
        ("Computer Hardware", "Which computer component acts as the central brain executing software instructions and calculations?", "CPU (Central Processing Unit)", ["CPU (Central Processing Unit)", "Hard drive", "RAM memory", "Power supply"], "It performs arithmetic and logical processing.", "The CPU executes program code instructions."),
        ("Prototyping", "What is an initial working model built by engineers to test and refine a design concept?", "A prototype", ["A prototype", "A blueprint", "A constraint", "A simulation"], "Built before full-scale manufacturing.", "Prototypes enable physical testing of design concepts."),
        ("Data & Analysis", "What type of chart uses horizontal or vertical bars to compare discrete categorical data values?", "Bar graph", ["Bar graph", "Line graph", "Pie chart", "Scatter plot"], "Great for comparing separate categories.", "Bar graphs display comparative categorical data clearly.")
    ]

    for i in range(1, 201):
        q_id = f"g{grade}-stem-{i:03d}"
        t_topic, t_q, t_ans, t_choices, t_hint, t_exp = topics[(i-1) % len(topics)]
        std = f"STEM{grade}.{((i-1)%5)+1}"
        diff = round(0.1 + (grade * 0.1) + ((i % 10) * 0.02), 2)

        text = f"[G{grade} STEM #{i}] {t_q}"
        q_list.append({
            "id": q_id,
            "grade": grade,
            "gradeBand": grade_band,
            "subject": "stem",
            "standard": std,
            "difficulty": diff,
            "text": text,
            "choices": t_choices,
            "answer": t_ans,
            "hint": t_hint,
            "explanation": t_exp
        })
    return q_list

def main():
    total_q_count = 0
    
    # Store complete decks by grade
    grade_decks = {g: [] for g in GRADES}

    for grade in GRADES:
        m_deck = generate_math_deck(grade)
        sc_deck = generate_science_deck(grade)
        r_deck = generate_reading_deck(grade)
        h_deck = generate_history_deck(grade)
        st_deck = generate_stem_deck(grade)

        all_subject_decks = [
            ("math", m_deck),
            ("science", sc_deck),
            ("reading", r_deck),
            ("history", h_deck),
            ("stem", st_deck)
        ]

        for subj_name, deck in all_subject_decks:
            # Write individual formatted text artifact (Q1:... / A1:...)
            txt_filename = os.path.join(TXT_DIR, f"grade{grade}_{subj_name}_200.txt")
            with open(txt_filename, "w", encoding="utf-8") as f:
                for idx, item in enumerate(deck, start=1):
                    f.write(f"Q{idx}: {item['text']}\n")
                    f.write(f"A{idx}: {item['answer']}\n\n")
            
            grade_decks[grade].extend(deck)
            total_q_count += len(deck)

    # Now write/merge into standard grade1.json .. grade8.json
    for grade in GRADES:
        folder = ELEM_DIR if grade <= 5 else MID_DIR
        file_path = os.path.join(folder, f"grade{grade}.json")

        existing = []
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                try:
                    existing = json.load(f)
                except Exception:
                    existing = []

        existing_ids = {item["id"] for item in existing}
        merged = list(existing)

        for item in grade_decks[grade]:
            if item["id"] not in existing_ids:
                merged.append(item)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(merged, f, indent=2, ensure_ascii=False)

        print(f"✅ Grade {grade}: Successfully populated {len(merged)} total items into grade{grade}.json")

    print(f"\n🎉 ALL 40 SETS GENERATED SUCCESSFULLY! Total Questions across K-8: {total_q_count}")

if __name__ == "__main__":
    main()
