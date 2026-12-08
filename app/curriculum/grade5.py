from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Natural numbers, divisibility, fractions, decimals and percentages, plus first steps in geometry.",
    "topics": [
        topic("Natural numbers", "Place value, reading, comparing and rounding large numbers", [
            lesson("Place value", """
Natural number — a counting number: 1, 2, 3, …
Digit — one of the ten symbols 0–9
Place value — what a digit is worth because of its position
""", """
## Classes and places
A number is read in groups of three digits: units, thousands, millions.
In **4 052 310** the digit 5 stands in the ten-thousands place, so it is worth $50\\,000$.
- Expanded form: $4\\,052\\,310 = 4\\,000\\,000 + 50\\,000 + 2\\,000 + 300 + 10$
- A zero keeps an empty place: in $705$ there are no tens.
""", [
                q("What is the digit 7 worth in 3 704 115?", "700 000", "70 000", "7 000"),
                q("Which number is 'two million forty thousand'?", "2 040 000", "2 400 000", "2 000 040"),
                q("How many digits does one million have?", "7", "6", "8"),
            ]),
            lesson("Comparing and rounding", """
Rounding — replacing a number with a close 'round' number
Rounding place — the place we round to
""", """
## Comparing
A number with more digits is greater. With the same number of digits, compare from the left.
## Rounding
Look at the digit to the right of the rounding place: **0–4** round down, **5–9** round up.
- $48\\,362 \\approx 48\\,000$ (to thousands)
- $48\\,562 \\approx 49\\,000$ (to thousands)
""", [
                q("Round 6 451 to the nearest hundred.", "6 500", "6 400", "6 000"),
                q("Which is greater: 90 999 or 100 001?", "100 001", "90 999", "They are equal"),
                q("Round 72 950 to the nearest thousand.", "73 000", "72 000", "72 900"),
            ]),
        ], [
            ("Round 3 846 to the nearest hundred.", "3800", "Look at the tens digit: 4 < 5, so round down."),
            ("Write the number 5 000 000 + 30 000 + 600 + 7 in digits (without spaces).", "5030607",
             "Fill the empty places with zeros."),
            ("How many three-digit natural numbers are there?", "900", "From 100 to 999: 999 − 100 + 1."),
        ]),

        topic("Operations and order", "The four operations, order of operations and properties", [
            lesson("Order of operations", """
Expression — numbers joined by operation signs
Order of operations — brackets, then × and ÷, then + and −
""", """
## The rule
1. Work inside **brackets** first.
2. Then **multiplication and division** from left to right.
3. Then **addition and subtraction** from left to right.
$$20 - 3 \\cdot 4 = 20 - 12 = 8$$
$$(20 - 3) \\cdot 4 = 17 \\cdot 4 = 68$$
""", [
                q("Calculate 18 + 6 · 3.", "36", "72", "27"),
                q("Calculate (40 − 4) : 6.", "6", "39", "36"),
                q("Calculate 100 − 60 : 5 · 2.", "76", "4", "94", why="60 : 5 = 12, 12 · 2 = 24, 100 − 24 = 76."),
            ]),
            lesson("Properties of operations", """
Commutative property — the order does not change the result: $a+b=b+a$
Associative property — grouping does not matter: $(a+b)+c=a+(b+c)$
Distributive property — $a(b+c)=ab+ac$
""", """
## Calculating smartly
- $25 \\cdot 37 \\cdot 4 = (25 \\cdot 4) \\cdot 37 = 3700$
- $17 \\cdot 99 = 17 \\cdot (100 - 1) = 1700 - 17 = 1683$
- $48 + 77 + 52 = (48 + 52) + 77 = 177$
""", [
                q("Which property is used: 7 · (10 + 2) = 70 + 14?", "Distributive", "Commutative", "Associative"),
                q("Calculate smartly: 4 · 73 · 25.", "7300", "730", "2920"),
                q("Calculate 35 · 101.", "3535", "3505", "3355"),
            ]),
        ], [
            ("Calculate 56 : 7 + 3 · 9.", "35", "Multiply and divide first."),
            ("Calculate (125 − 25) · 8 : 4.", "200", "Brackets first, then left to right."),
            ("Calculate smartly: 125 · 64 · 8 : 1000 (the answer is a number).", "64", "125 · 8 = 1000."),
        ]),

        topic("Divisibility", "Factors, multiples, prime numbers and divisibility rules", [
            lesson("Factors and multiples", """
Factor (divisor) — a number that divides another without a remainder
Multiple — the result of multiplying a number by 1, 2, 3, …
""", """
## Factors and multiples
- Factors of 12: $1, 2, 3, 4, 6, 12$
- Multiples of 12: $12, 24, 36, \\dots$ (there are infinitely many)
## Divisibility rules
- by **2**: the last digit is even
- by **3**: the sum of digits is divisible by 3
- by **5**: the last digit is 0 or 5
- by **9**: the sum of digits is divisible by 9
- by **10**: the last digit is 0
""", [
                q("Which number is divisible by 9?", "4 518", "4 517", "4 519", why="4 + 5 + 1 + 8 = 18."),
                q("How many factors does 18 have?", "6", "4", "5", why="1, 2, 3, 6, 9, 18."),
                q("Which number is a multiple of 7?", "91", "81", "97"),
            ]),
            lesson("Prime numbers", """
Prime number — has exactly two factors: 1 and itself
Composite number — has more than two factors
Prime factorization — writing a number as a product of primes
""", """
## Primes
The first primes: $2, 3, 5, 7, 11, 13, 17, 19, 23, 29$. The number 1 is neither prime nor composite.
## Factorization
Divide by the smallest prime again and again:
$$84 = 2 \\cdot 42 = 2 \\cdot 2 \\cdot 21 = 2^2 \\cdot 3 \\cdot 7$$
""", [
                q("Which number is prime?", "37", "39", "51", why="39 = 3·13 and 51 = 3·17."),
                q("The prime factorization of 60 is…", "2² · 3 · 5", "2 · 3 · 10", "4 · 15"),
                q("Is 1 a prime number?", "No", "Yes", "Only sometimes"),
            ]),
        ], [
            ("What is the smallest prime number?", "2", "It is the only even prime."),
            ("Find the sum of all prime numbers between 20 and 30.", "52", "23 + 29."),
            ("Which digit can replace * so that 52*4 is divisible by 9? Give the digit.", "7",
             "5 + 2 + 4 = 11; the next multiple of 9 is 18."),
        ]),

        topic("GCD and LCM", "Greatest common divisor and least common multiple", [
            lesson("Greatest common divisor", """
Common divisor — divides each of the numbers
GCD — the greatest common divisor
Coprime numbers — numbers with GCD = 1
""", """
## Finding the GCD
Factor both numbers and take the **common** primes with the smaller powers.
$$24 = 2^3 \\cdot 3, \\quad 36 = 2^2 \\cdot 3^2$$
$$\\text{GCD}(24, 36) = 2^2 \\cdot 3 = 12$$
""", [
                q("GCD(18, 30) = ?", "6", "3", "90"),
                q("Which numbers are coprime?", "8 and 15", "6 and 9", "10 and 25"),
                q("GCD(45, 60) = ?", "15", "5", "180"),
            ]),
            lesson("Least common multiple", """
Common multiple — is divisible by each of the numbers
LCM — the least common multiple
""", """
## Finding the LCM
Take **all** primes from the factorizations with the larger powers.
$$\\text{LCM}(24, 36) = 2^3 \\cdot 3^2 = 72$$
Useful fact: $\\text{GCD}(a,b) \\cdot \\text{LCM}(a,b) = a \\cdot b$.
""", [
                q("LCM(4, 6) = ?", "12", "24", "2"),
                q("LCM(9, 12) = ?", "36", "108", "3"),
                q("If GCD(a, b) = 4 and a · b = 96, then LCM(a, b) = ?", "24", "92", "384"),
            ]),
        ], [
            ("Find GCD(48, 72).", "24", "48 = 2⁴·3, 72 = 2³·3²."),
            ("Find LCM(15, 20).", "60", "15 = 3·5, 20 = 2²·5."),
            ("Two buses leave the station every 12 and every 18 minutes. They left together at 8:00. "
             "After how many minutes will they leave together again?", "36", "Find the LCM of 12 and 18."),
        ]),

        topic("Common fractions", "Parts of a whole, equivalent fractions and comparing fractions", [
            lesson("What a fraction means", """
Numerator — the number above the line: how many parts are taken
Denominator — the number below the line: into how many parts the whole is split
Proper fraction — the numerator is less than the denominator
""", """
## A fraction is a part of a whole
$\\frac{3}{4}$ means: split the whole into 4 equal parts and take 3 of them.
- To find $\\frac{3}{4}$ of 20: $20 : 4 \\cdot 3 = 15$
- A fraction is also a division: $\\frac{3}{4} = 3 : 4$
""", [
                q("Find 2/5 of 35.", "14", "7", "21"),
                q("In 7/9, what is 9 called?", "Denominator", "Numerator", "Factor"),
                q("Which fraction is proper?", "5/8", "8/5", "8/8"),
            ]),
            lesson("Equivalent fractions and comparing", """
Main property of a fraction — multiplying or dividing the numerator and the denominator by the same number gives an equal fraction
Reducing — dividing both parts by their common factor
Common denominator — the same denominator for several fractions
""", """
## Equivalent fractions
$$\\frac{2}{3} = \\frac{4}{6} = \\frac{8}{12}, \\qquad \\frac{18}{24} = \\frac{3}{4}$$
## Comparing
Bring the fractions to a common denominator and compare the numerators:
$$\\frac{3}{4} = \\frac{9}{12}, \\quad \\frac{2}{3} = \\frac{8}{12}, \\quad \\text{so } \\frac{3}{4} > \\frac{2}{3}$$
""", [
                q("Reduce 12/18.", "2/3", "6/9", "3/2"),
                q("Which is greater: 5/6 or 7/9?", "5/6", "7/9", "They are equal", why="15/18 > 14/18."),
                q("Which fraction equals 3/5?", "12/20", "6/15", "9/10"),
            ]),
        ], [
            ("Reduce 24/36. Write the answer as a/b.", "2/3", "Divide by GCD(24, 36) = 12."),
            ("A class has 30 students; 3/5 of them are girls. How many girls are there?", "18", "30 : 5 · 3."),
            ("3/8 of a number is 24. Find the number.", "64", "24 : 3 · 8."),
        ]),

        topic("Adding and subtracting fractions", "Fractions with the same and different denominators, mixed numbers", [
            lesson("Same denominators", """
Like fractions — fractions with the same denominator
Mixed number — a whole part and a fraction: $2\\frac{1}{3}$
Improper fraction — the numerator is greater than or equal to the denominator
""", """
## Add or subtract the numerators
$$\\frac{3}{7} + \\frac{2}{7} = \\frac{5}{7}, \\qquad \\frac{5}{9} - \\frac{1}{9} = \\frac{4}{9}$$
## Mixed numbers
$$2\\frac{1}{3} = \\frac{2 \\cdot 3 + 1}{3} = \\frac{7}{3}$$
""", [
                q("3/11 + 5/11 = ?", "8/11", "8/22", "15/11"),
                q("Write 3 1/4 as an improper fraction.", "13/4", "7/4", "12/4"),
                q("1 − 3/8 = ?", "5/8", "2/8", "3/7"),
            ]),
            lesson("Different denominators", """
Least common denominator — the LCM of the denominators
Additional factor — what each fraction is multiplied by
""", """
## Bring to a common denominator first
$$\\frac{1}{4} + \\frac{1}{6} = \\frac{3}{12} + \\frac{2}{12} = \\frac{5}{12}$$
$$\\frac{5}{6} - \\frac{3}{8} = \\frac{20}{24} - \\frac{9}{24} = \\frac{11}{24}$$
""", [
                q("1/2 + 1/3 = ?", "5/6", "2/5", "1/6"),
                q("3/4 − 1/6 = ?", "7/12", "2/2", "1/12"),
                q("The least common denominator of 1/8 and 1/12 is…", "24", "96", "4"),
            ]),
        ], [
            ("Calculate 2/9 + 4/9. Write the answer as a reduced fraction a/b.", "2/3", "6/9 can be reduced."),
            ("Calculate 3/4 + 2/5. Write the answer as an improper fraction a/b.", "23/20", "The common denominator is 20."),
            ("Calculate 2 1/2 − 1 2/3. Write the answer as a/b.", "5/6", "5/2 − 5/3 = 15/6 − 10/6."),
        ]),

        topic("Multiplying and dividing fractions", "Products, reciprocals and division of fractions", [
            lesson("Multiplying fractions", """
Product of fractions — numerator times numerator, denominator times denominator
Cancelling — reducing before multiplying
""", """
## The rule
$$\\frac{a}{b} \\cdot \\frac{c}{d} = \\frac{a \\cdot c}{b \\cdot d}$$
$$\\frac{4}{9} \\cdot \\frac{3}{8} = \\frac{4 \\cdot 3}{9 \\cdot 8} = \\frac{1}{6}$$
A whole number is a fraction with denominator 1: $\\frac{2}{7} \\cdot 3 = \\frac{6}{7}$.
""", [
                q("2/3 · 3/5 = ?", "2/5", "6/8", "5/8"),
                q("5/6 · 12 = ?", "10", "60/6", "72/5"),
                q("3/4 · 4/3 = ?", "1", "12/7", "0"),
            ]),
            lesson("Dividing fractions", """
Reciprocal — the fraction turned upside down: for $\\frac{a}{b}$ it is $\\frac{b}{a}$
""", """
## Divide = multiply by the reciprocal
$$\\frac{a}{b} : \\frac{c}{d} = \\frac{a}{b} \\cdot \\frac{d}{c}$$
$$\\frac{3}{5} : \\frac{9}{10} = \\frac{3}{5} \\cdot \\frac{10}{9} = \\frac{2}{3}$$
""", [
                q("The reciprocal of 7/2 is…", "2/7", "7/2", "−7/2"),
                q("1/2 : 1/4 = ?", "2", "1/8", "1/2"),
                q("6 : 3/4 = ?", "8", "9/2", "18/4"),
            ]),
        ], [
            ("Calculate 3/7 · 14/9. Write the answer as a/b.", "2/3", "Cancel 7 and 14, then 3 and 9."),
            ("Calculate 5/8 : 5/12. Write the answer as a/b.", "3/2", "Multiply by 12/5."),
            ("A recipe needs 3/4 of a cup of sugar for one cake. How many cakes can be made with 6 cups?", "8",
             "Divide 6 by 3/4."),
        ]),

        topic("Decimals", "Decimal fractions, comparing and the four operations", [
            lesson("Decimal fractions", """
Decimal — a fraction with denominator 10, 100, 1000… written with a point: 0.35
Tenths, hundredths, thousandths — the places after the point
""", """
## Reading decimals
$$0.35 = \\frac{35}{100}, \\qquad 2.7 = 2\\frac{7}{10}$$
## Comparing
Make the same number of digits after the point by adding zeros: $0.5 = 0.50 > 0.45$.
""", [
                q("Write 7/100 as a decimal.", "0.07", "0.7", "7.100"),
                q("Which is greater: 0.6 or 0.58?", "0.6", "0.58", "They are equal"),
                q("3.04 means…", "3 and 4 hundredths", "3 and 4 tenths", "34 hundredths"),
            ]),
            lesson("Operations with decimals", """
Decimal point — separates the whole part from the fraction part
""", """
## Adding and subtracting: point under point
$$12.5 + 3.75 = 16.25$$
## Multiplying: count the digits after the points
$$0.3 \\cdot 0.4 = 0.12, \\qquad 2.5 \\cdot 1.2 = 3$$
## Dividing by a decimal: move the points in both numbers
$$4.8 : 0.6 = 48 : 6 = 8$$
""", [
                q("0.2 · 0.3 = ?", "0.06", "0.6", "0.006"),
                q("7.5 − 2.75 = ?", "4.75", "5.25", "4.25"),
                q("1.44 : 1.2 = ?", "1.2", "0.12", "12"),
            ]),
        ], [
            ("Calculate 3.6 + 0.48.", "4.08", "Write the points under each other."),
            ("Calculate 2.4 · 0.5.", "1.2", "24 · 5 = 120, then 2 digits after the point."),
            ("Calculate (6.3 − 1.8) : 0.15.", "30", "4.5 : 0.15 = 450 : 15."),
        ]),

        topic("Percentages", "What a percent is, finding a percent of a number and a number from its percent", [
            lesson("Percent of a number", """
Percent — one hundredth: $1\\% = 0.01$
""", """
## Percent as a decimal
$$25\\% = 0.25, \\quad 4\\% = 0.04, \\quad 150\\% = 1.5$$
## Percent of a number
$$30\\% \\text{ of } 80 = 0.3 \\cdot 80 = 24$$
""", [
                q("Write 7% as a decimal.", "0.07", "0.7", "7.0"),
                q("Find 20% of 150.", "30", "3", "300"),
                q("50% of a number is…", "its half", "its quarter", "double the number"),
            ]),
            lesson("Number from its percent", """
Whole — the number that is 100%
""", """
## Finding the whole
If $15\\%$ of a number is $45$, then $1\\%$ is $3$ and $100\\%$ is $300$:
$$45 : 0.15 = 300$$
## What percent one number is of another
$$\\frac{12}{48} \\cdot 100\\% = 25\\%$$
""", [
                q("10% of a number is 8. Find the number.", "80", "0.8", "18"),
                q("What percent is 9 of 36?", "25%", "4%", "40%"),
                q("A price of 200 tenge grew by 10%. The new price is…", "220 tenge", "210 tenge", "300 tenge"),
            ]),
        ], [
            ("Find 15% of 240.", "36", "0.15 · 240."),
            ("A book costs 1 600 tenge. With a discount it costs 1 200 tenge. What is the discount in percent?",
             "25", "400 out of 1 600."),
            ("After a 20% price rise a jacket costs 9 600 tenge. What was the old price in tenge?", "8000",
             "9 600 is 120% of the old price."),
        ]),

        topic("Angles and shapes", "Angles, triangles, perimeter and area of rectangles", [
            lesson("Angles", """
Angle — two rays from one point
Acute angle — less than 90°
Right angle — exactly 90°
Obtuse angle — between 90° and 180°
Straight angle — 180°
""", """
## Measuring angles
Angles are measured in degrees with a protractor.
- Adjacent angles on a straight line add up to $180^\\circ$.
- The angles of any triangle add up to $180^\\circ$.
$$\\angle A + \\angle B + \\angle C = 180^\\circ$$
""", [
                q("An angle of 120° is…", "obtuse", "acute", "right"),
                q("Two angles of a triangle are 50° and 60°. The third one is…", "70°", "90°", "110°"),
                q("A straight angle is…", "180°", "90°", "360°"),
            ]),
            lesson("Perimeter and area", """
Perimeter — the length of the border of a shape
Area — how much flat space a shape covers, in square units
""", """
## Rectangle with sides a and b
$$P = 2(a + b), \\qquad S = a \\cdot b$$
## Square with side a
$$P = 4a, \\qquad S = a^2$$
Units: $1\\ \\text{m}^2 = 10\\,000\\ \\text{cm}^2$.
""", [
                q("Area of a rectangle 6 cm by 4 cm?", "24 cm²", "20 cm²", "10 cm²"),
                q("Perimeter of a square with side 7 m?", "28 m", "49 m", "14 m"),
                q("A square has area 81 cm². Its side is…", "9 cm", "40.5 cm", "27 cm"),
            ]),
        ], [
            ("Find the perimeter of a rectangle with sides 12 cm and 5 cm (in cm).", "34", "P = 2(a + b)."),
            ("A rectangle has area 96 m² and one side 8 m. Find its perimeter (in m).", "40",
             "The other side is 96 : 8."),
            ("One angle of a triangle is 90°, and the second is twice the third. Find the smallest angle (in degrees).",
             "30", "The other two angles add up to 90°."),
        ]),
    ],
}
