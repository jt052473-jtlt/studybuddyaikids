#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Generator for 200 Grade 5 Math Questions
Generates 200 original Grade 5 Math questions with answers in Q1: [question] / A1: [answer] format and JSON format.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRADE5_FILE = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5.json")

def generate_200_g5_math():
    questions = []
    
    # 1. Place Value (up to Millions) (Q1 - Q25)
    pv_data = [
        ("What is the digit in the ten-thousands place in 4,582,193?", "8"),
        ("What is the value of the digit 7 in 7,415,200?", "7,000,000"),
        ("Write four million, two hundred thousand, six hundred in standard form.", "4,200,600"),
        ("Round 3,849,215 to the nearest hundred thousand.", "3,800,000"),
        ("Which is greater: 5,612,400 or 5,621,400?", "5,621,400"),
        ("What is 10 times the value of 5,000?", "50,000"),
        ("What is 1/10 of 40,000?", "4,000"),
        ("Round 6,499,999 to the nearest million.", "6,000,000"),
        ("In 8,842,100, how many times greater is the first 8 than the second 8?", "10 times greater"),
        ("Write 2,504,080 in expanded form.", "(2 × 1,000,000) + (5 × 100,000) + (4 × 1,000) + (8 × 10)"),
        ("What is the smallest 7-digit number you can make using the digits 3, 0, 9, 1, 5, 8, 2?", "1,023,589"),
        ("What is the place value of the 9 in 9,140,523?", "Millions"),
        ("Round 7,352,810 to the nearest ten thousand.", "7,350,000"),
        ("Which number is equal to 300,000 + 4,000 + 50 + 2?", "304,052"),
        ("What is 1,000,000 minus 1?", "999,999"),
        ("In the number 6,754,321, which digit is in the thousands place?", "4"),
        ("Round 1,234,567 to the nearest thousand.", "1,235,000"),
        ("Compare using < or >: 8,901,234 ___ 8,910,234", "<"),
        ("What is 100 times 6,500?", "650,000"),
        ("What is 1/100 of 700,000?", "7,000"),
        ("Write 9,000,000 + 300,000 + 7,000 + 400 in standard form.", "9,307,400"),
        ("What is the largest 6-digit number?", "999,999"),
        ("Round 5,555,555 to the nearest million.", "6,000,000"),
        ("Which place value is 100 times smaller than the millions place?", "Ten-thousands place"),
        ("How many hundred thousands are in 2,000,000?", "20")
    ]
    for q, a in pv_data:
        questions.append((q, a, "Place value up to millions"))

    # 2. Multi-digit Multiplication & Division (Q26 - Q50)
    mult_div_data = [
        ("What is 425 × 14?", "5,950"),
        ("What is 612 × 23?", "14,076"),
        ("Solve: 1,440 ÷ 12", "120"),
        ("Solve: 2,550 ÷ 25", "102"),
        ("What is 308 × 45?", "13,860"),
        ("Solve: 4,800 ÷ 60", "80"),
        ("What is 750 × 20?", "15,000"),
        ("Solve: 3,750 ÷ 15", "250"),
        ("What is 516 × 32?", "16,512"),
        ("Solve: 7,290 ÷ 90", "81"),
        ("A bakery bakes 125 boxes of cookies per day with 24 cookies in each box. How many cookies are baked?", "3,000 cookies"),
        ("Solve: 9,600 ÷ 32", "300"),
        ("What is 840 × 15?", "12,600"),
        ("Solve: 5,400 ÷ 45", "120"),
        ("What is 999 × 11?", "10,989"),
        ("Solve: 1,875 ÷ 25", "75"),
        ("What is 240 × 35?", "8,400"),
        ("Solve: 6,300 ÷ 70", "90"),
        ("A school has 480 students split equally into 16 classrooms. How many students are in each classroom?", "30 students"),
        ("What is 650 × 12?", "7,800"),
        ("Solve: 8,100 ÷ 90", "90"),
        ("What is 342 × 28?", "9,576"),
        ("Solve: 4,200 ÷ 14", "300"),
        ("What is 180 × 50?", "9,000"),
        ("Solve: 5,600 ÷ 80", "70")
    ]
    for q, a in mult_div_data:
        questions.append((q, a, "Multi-digit multiplication and division"))

    # 3. Fractions (Adding, Subtracting, Multiplying) (Q51 - Q75)
    frac_data = [
        ("What is 1/4 + 2/5?", "9/20"),
        ("What is 5/6 - 1/3?", "1/2"),
        ("What is 2/3 × 3/4?", "1/2"),
        ("What is 3/5 + 1/2?", "1 1/10 (or 11/10)"),
        ("What is 7/8 - 1/4?", "5/8"),
        ("What is 4/5 × 2/3?", "8/15"),
        ("What is 3 1/2 + 2 1/4?", "5 3/4"),
        ("What is 4 2/3 - 1 1/6?", "3 1/2"),
        ("What is 3/8 of 24?", "9"),
        ("What is 5/6 × 12?", "10"),
        ("What is 1/2 + 1/3 + 1/6?", "1"),
        ("What is 9/10 - 2/5?", "1/2"),
        ("What is 3/4 × 4/5?", "3/5"),
        ("What is 2 1/3 + 1 1/2?", "3 5/6"),
        ("What is 5 - 2 3/4?", "2 1/4"),
        ("What is 1/3 ÷ 4?", "1/12"),
        ("What is 5 ÷ 1/2?", "10"),
        ("What is 2/5 of 45?", "18"),
        ("What is 3 3/4 - 1 1/2?", "2 1/4"),
        ("What is 7/12 + 1/4?", "5/6"),
        ("What is 4/7 × 14?", "8"),
        ("What is 1/5 ÷ 3?", "1/15"),
        ("What is 6 ÷ 1/3?", "18"),
        ("What is 5/8 + 3/4?", "1 3/8 (or 11/8)"),
        ("What is 3/10 × 5/6?", "1/4")
    ]
    for q, a in frac_data:
        questions.append((q, a, "Fractions"))

    # 4. Decimals (Place Value & Operations) (Q76 - Q100)
    dec_data = [
        ("What is 3.45 + 2.8?", "6.25"),
        ("What is 8.75 - 3.4?", "5.35"),
        ("What is 0.6 × 0.4?", "0.24"),
        ("What is 4.2 × 100?", "420"),
        ("What is 15.6 ÷ 3?", "5.2"),
        ("What is the place value of the 7 in 12.375?", "Hundredths"),
        ("Round 4.862 to the nearest tenth.", "4.9"),
        ("Round 9.148 to the nearest hundredth.", "9.15"),
        ("Which is greater: 0.509 or 0.51?", "0.51"),
        ("What is 12.4 × 0.5?", "6.2"),
        ("What is 9.6 ÷ 0.3?", "32"),
        ("What is 7.05 + 14.9?", "21.95"),
        ("What is 20 - 6.35?", "13.65"),
        ("What is 0.08 × 1,000?", "80"),
        ("What is 45.6 ÷ 10?", "4.56"),
        ("Write 3/100 as a decimal.", "0.03"),
        ("Write 0.75 as a fraction in simplest form.", "3/4"),
        ("What is 1.25 + 3.8 + 0.45?", "5.5"),
        ("What is 10.5 - 4.82?", "5.68"),
        ("What is 2.5 × 1.4?", "3.5"),
        ("What is 8.4 ÷ 0.2?", "42"),
        ("What is 0.004 × 100?", "0.4"),
        ("What is 78.9 ÷ 100?", "0.789"),
        ("Compare using < or >: 3.08 ___ 3.008", ">"),
        ("Round 0.999 to the nearest tenth.", "1.0")
    ]
    for q, a in dec_data:
        questions.append((q, a, "Decimals"))

    # 5. Volume, Area, and Perimeter (Q101 - Q125)
    geom_data = [
        ("A box has a length of 5 cm, width of 4 cm, and height of 3 cm. What is its volume?", "60 cm³"),
        ("A rectangular garden is 12 meters long and 8 meters wide. What is its area?", "96 square meters"),
        ("A square rug has side lengths of 7 feet. What is its perimeter?", "28 feet"),
        ("A cube has edge lengths of 4 inches. What is its volume?", "64 cubic inches"),
        ("A rectangle has a perimeter of 30 cm. If the length is 10 cm, what is the width?", "5 cm"),
        ("Find the volume of a prism with a base area of 25 sq cm and a height of 6 cm.", "150 cm³"),
        ("A playground is 20 meters long and 15 meters wide. What is its perimeter?", "70 meters"),
        ("What is the area of a square with a side length of 9 cm?", "81 sq cm"),
        ("A rectangular prism has a length of 10 m, width of 2 m, and height of 5 m. What is its volume?", "100 m³"),
        ("A picture frame measures 8 inches by 10 inches. What is its perimeter?", "36 inches"),
        ("A storage unit is 6 ft long, 5 ft wide, and 8 ft tall. What is its volume?", "240 cubic feet"),
        ("If a rectangle has an area of 48 sq meters and a width of 6 meters, what is its length?", "8 meters"),
        ("What is the perimeter of a regular pentagon with sides of 6 cm?", "30 cm"),
        ("A box is 8 cm long, 3 cm wide, and 4 cm high. What is its volume?", "96 cm³"),
        ("A soccer field is 100 yards long and 60 yards wide. What is its area?", "6,000 square yards"),
        ("A cube has a volume of 27 cm³. What is the length of one side?", "3 cm"),
        ("What is the perimeter of a triangle with sides of 5 cm, 12 cm, and 13 cm?", "30 cm"),
        ("A sandbox has a length of 4 ft, width of 3 ft, and height of 1 ft. What is its volume?", "12 cubic feet"),
        ("A floor measures 14 feet by 10 feet. What is its area?", "140 square feet"),
        ("What is the perimeter of a square with an area of 36 sq inches?", "24 inches"),
        ("A tissue box has a base area of 40 sq cm and a height of 10 cm. What is its volume?", "400 cm³"),
        ("A rectangular swimming pool is 25 m long and 10 m wide. What is its perimeter?", "70 meters"),
        ("A rectangular desk top is 4 feet long and 2 feet wide. What is its area?", "8 square feet"),
        ("A fish tank is 12 inches long, 8 inches wide, and 10 inches tall. What is its volume?", "960 cubic inches"),
        ("What is the perimeter of an equilateral triangle with 9 cm side lengths?", "27 cm")
    ]
    for q, a in geom_data:
        questions.append((q, a, "Volume, area, and perimeter"))

    # 6. Order of Operations / Expressions (Q126 - Q150)
    pemdas_data = [
        ("Evaluate: (8 + 4) × 3", "36"),
        ("Evaluate: 20 - 4 × 3", "8"),
        ("Evaluate: (15 - 5) ÷ (2 + 3)", "2"),
        ("Evaluate: 6 + 2 × (9 - 3)", "18"),
        ("Evaluate: 5² + 10", "35"),
        ("Evaluate: (4 + 6) × (12 - 7)", "50"),
        ("Evaluate: 40 ÷ (5 × 2)", "4"),
        ("Evaluate: 18 - (6 + 4) ÷ 2", "13"),
        ("Evaluate: 3 × (4 + 2) - 5", "13"),
        ("Evaluate: (10 + 2²) × 3", "42"),
        ("Evaluate: 50 - 5 × 6", "20"),
        ("Evaluate: 24 ÷ (8 - 2) + 7", "11"),
        ("Evaluate: (7 + 3) ÷ 2 × 4", "20"),
        ("Evaluate: 9 + 3 × 5 - 2", "22"),
        ("Evaluate: (16 ÷ 4) + (3 × 5)", "19"),
        ("Evaluate: 30 - (4² + 2)", "14"),
        ("Evaluate: 8 × (10 - 7) + 6", "30"),
        ("Evaluate: (25 - 5) ÷ 4 + 8", "13"),
        ("Evaluate: 2 × (3 + 5)²", "128"),
        ("Evaluate: 100 ÷ (20 - 15) × 2", "40"),
        ("Evaluate: (6 × 3) - (12 ÷ 4)", "15"),
        ("Evaluate: 7 + 4 × (10 - 8)", "15"),
        ("Evaluate: (45 ÷ 9) + (7 × 3)", "26"),
        ("Evaluate: 15 + 15 ÷ 3", "20"),
        ("Evaluate: 4 × (8 + 2) - 10", "30")
    ]
    for q, a in pemdas_data:
        questions.append((q, a, "Order of operations"))

    # 7. Word Problems (Q151 - Q175)
    word_data = [
        ("Maya has 3/4 cup of sugar. She uses 1/2 cup for cookies. How much sugar is left?", "1/4 cup"),
        ("Leo ran 2.5 miles on Monday and 3.8 miles on Tuesday. How many total miles did he run?", "6.3 miles"),
        ("A bakery makes 480 cupcakes and puts 12 in each box. How many boxes do they fill?", "40 boxes"),
        ("Ethan earns $12.50 per hour yard work. How much does he earn working 4 hours?", "$50.00"),
        ("A ribbon is 4.5 meters long. If Sarah cuts it into 5 equal pieces, how long is each piece?", "0.9 meters"),
        ("Lucas had $50. He bought a book for $14.95 and a toy for $12.50. How much money does he have left?", "$22.55"),
        ("A recipe needs 2 1/2 cups of flour. If Ben makes double the recipe, how much flour does he need?", "5 cups"),
        ("A truck transports 18 crates. Each crate weighs 250 pounds. What is the total weight?", "4,500 pounds"),
        ("Emma bought 4 notebooks for $2.25 each. How much did she spend in total?", "$9.00"),
        ("A water bottle holds 0.75 liters. How many liters are in 8 water bottles?", "6 liters"),
        ("Oliver read 1/3 of a book on Saturday and 2/5 on Sunday. What fraction of the book did he read in total?", "11/15"),
        ("A farmer harvested 1,200 apples and packed them into boxes of 30. How many boxes were filled?", "40 boxes"),
        ("A car travels at 60 miles per hour. How far does it travel in 3.5 hours?", "210 miles"),
        ("Chloe saved $120. She spent 1/4 of her savings on a game. How much did she spend?", "$30"),
        ("A rectangular pool is 15 meters long and 8 meters wide. What is the area of the pool surface?", "120 square meters"),
        ("Jackson bought a pizza cut into 8 slices. He ate 3 slices. What fraction of the pizza remains?", "5/8"),
        ("A movie lasts 135 minutes. How many hours and minutes long is the movie?", "2 hours and 15 minutes"),
        ("Mia bought 3.5 pounds of apples at $2.00 per pound. How much did she pay?", "$7.00"),
        ("A rope is 18 feet long. If it is cut into 3/4-foot pieces, how many pieces are created?", "24 pieces"),
        ("Noah walked 1.2 km to school, 0.8 km to the park, and 1.5 km back home. What is his total distance?", "3.5 km"),
        ("A factory produces 3,600 toys in an 8-hour shift. How many toys are produced per hour?", "450 toys"),
        ("Lily bought 6 juice packs for $1.50 each. How much change does she get from a $10 bill?", "$1.00"),
        ("An album has 120 trading cards. If Jack fills 3/4 of the album, how many cards does he have?", "90 cards"),
        ("A crate weighs 4.8 kg. What is the total weight of 10 identical crates?", "48 kg"),
        ("Zoe earns 5 stars per completed lesson. How many lessons must she finish to collect 125 stars?", "25 lessons")
    ]
    for q, a in word_data:
        questions.append((q, a, "Word problems"))

    # 8. Graphs & Data / Coordinate Planes (Q176 - Q190)
    graph_data = [
        ("On a coordinate grid, what ordered pair represents the origin?", "(0, 0)"),
        ("If you start at (0, 0) and move 5 units right and 3 units up, what are your coordinates?", "(5, 3)"),
        ("In the ordered pair (4, 9), which number represents the horizontal x-axis distance?", "4"),
        ("In the ordered pair (7, 2), which number represents the vertical y-axis distance?", "2"),
        ("Point A is at (3, 5). If you move 2 units right and 1 unit up, what are the new coordinates?", "(5, 6)"),
        ("A bar graph shows 15 students like red, 22 like blue, and 18 like green. How many total students were surveyed?", "55 students"),
        ("On a line plot of pencil lengths, there are 4 dots above 5.5 inches. How many pencils measure 5.5 inches?", "4 pencils"),
        ("Point P is at (6, 8). If you move 3 units left, what are the new coordinates?", "(3, 8)"),
        ("What is the distance between point (2, 5) and point (2, 9) on a grid?", "4 units"),
        ("If point K is at (0, 4), on which axis does point K lie?", "Y-axis"),
        ("On a line plot, fractions recorded are 1/4, 1/4, 1/2, 1/2, 3/4. What is the total combined weight of these fractions?", "2 1/4"),
        ("Point R is at (8, 3). If you move 2 units down, what are the new coordinates?", "(8, 1)"),
        ("What is the distance between point (1, 4) and point (7, 4) on a grid?", "6 units"),
        ("In a coordinate plane, if x = 0 and y = 0, what is this point called?", "The origin"),
        ("A line graph shows temperatures: Mon 65°, Tue 70°, Wed 68°, Thu 72°. Which day was warmest?", "Thursday (72°)")
    ]
    for q, a in graph_data:
        questions.append((q, a, "Graphs and data interpretation"))

    # 9. Patterns & Number Sequences (Q191 - Q200)
    pattern_data = [
        ("What are the next two numbers in the pattern: 4, 8, 12, 16, __, __?", "20, 24"),
        ("Rule: Start at 5, add 6. What is the 5th term in the sequence?", "29"),
        ("What is the missing number in the pattern: 3, 9, 27, __, 243?", "81"),
        ("Rule A starts at 0 and adds 3. Rule B starts at 0 and adds 6. What is Rule B's 4th term?", "18"),
        ("What are the next two numbers in the pattern: 100, 90, 81, 73, __, __?", "66, 60"),
        ("Rule: Start at 2, multiply by 2. What is the 6th number in this sequence?", "64"),
        ("What is the missing number in the pattern: 1, 4, 9, 16, __, 36?", "25"),
        ("Rule A: 2, 4, 6, 8. Rule B: 6, 12, 18, 24. How many times greater is Rule B than Rule A?", "3 times greater"),
        ("What is the next number in the sequence: 0.2, 0.4, 0.6, 0.8, __?", "1.0"),
        ("What are the next two terms in the pattern: 1/2, 1, 1 1/2, 2, __, __?", "2 1/2, 3")
    ]
    for q, a in pattern_data:
        questions.append((q, a, "Patterns and number sequences"))

    return questions

def main():
    questions = generate_200_g5_math()

    # Verify count
    print(f"Generated {len(questions)} Grade 5 Math questions.")

    # Write formatted text file output artifact
    out_txt_file = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5_math_200.txt")
    with open(out_txt_file, "w", encoding="utf-8") as f:
        for idx, (q, a, topic) in enumerate(questions, start=1):
            f.write(f"Q{idx}: {q}\n")
            f.write(f"A{idx}: {a}\n\n")

    print(f"✅ Saved Q1-Q200 text output to {out_txt_file}")

if __name__ == "__main__":
    main()
