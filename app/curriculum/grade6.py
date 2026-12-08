from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Ratios and proportions, negative numbers, the coordinate plane, first equations, circles and data.",
    "topics": [
        topic("Ratios", "Comparing quantities, simplifying ratios and dividing in a ratio", [
            lesson("What a ratio is", """
Ratio — a comparison of two quantities by division, written a : b
Terms of a ratio — the numbers a and b
""", """
## Ratios
If a class has 12 girls and 18 boys, the ratio of girls to boys is $12 : 18 = 2 : 3$.
A ratio can be simplified like a fraction: divide both terms by the same number.
$$\\frac{12}{18} = \\frac{2}{3}$$
""", [
                q("Simplify 15 : 25.", "3 : 5", "5 : 3", "1 : 10"),
                q("There are 4 red and 6 blue pens. The ratio red : all pens is…", "2 : 5", "2 : 3", "4 : 6"),
                q("The ratio 0.5 : 2 equals…", "1 : 4", "5 : 2", "1 : 2"),
            ]),
            lesson("Dividing in a ratio", """
Parts — the total is split into a + b equal parts
""", """
## Example
Divide 60 in the ratio $2 : 3$.
- Total parts: $2 + 3 = 5$; one part: $60 : 5 = 12$
- The shares: $2 \\cdot 12 = 24$ and $3 \\cdot 12 = 36$
""", [
                q("Divide 40 in the ratio 1 : 3. The larger share is…", "30", "10", "13"),
                q("Divide 90 in the ratio 4 : 5. The smaller share is…", "40", "50", "45"),
                q("Sides of a rectangle are in the ratio 1 : 2, the perimeter is 36. The long side is…", "12", "6", "24"),
            ]),
        ], [
            ("Simplify the ratio 48 : 36 and write the first term when the second is 3.", "4", "Divide both by 12."),
            ("Divide 72 in the ratio 5 : 7. What is the larger share?", "42", "One part is 72 : 12."),
            ("Angles of a triangle are in the ratio 2 : 3 : 4. Find the largest angle (in degrees).", "80",
             "180 : 9 = 20."),
        ]),

        topic("Proportions", "Proportions, direct and inverse proportionality, scale", [
            lesson("Proportion and its main property", """
Proportion — an equality of two ratios: a : b = c : d
Extreme terms — a and d; middle terms — b and c
""", """
## Main property
The product of the extremes equals the product of the middles:
$$\\frac{a}{b} = \\frac{c}{d} \\;\\Rightarrow\\; a \\cdot d = b \\cdot c$$
Example: $\\frac{x}{6} = \\frac{10}{15} \\Rightarrow 15x = 60 \\Rightarrow x = 4$.
""", [
                q("Solve x : 4 = 9 : 12.", "3", "27", "16"),
                q("Is 3 : 5 = 9 : 15 a true proportion?", "Yes", "No", "Can't tell"),
                q("Solve 2/x = 8/20.", "5", "80", "4"),
            ]),
            lesson("Direct, inverse and scale", """
Direct proportion — one quantity grows k times, the other grows k times too
Inverse proportion — one grows k times, the other gets k times smaller
Scale — the ratio of a length on a map to the real length
""", """
## Direct
3 kg of apples cost 1 200 tenge, so 5 kg cost $1200 : 3 \\cdot 5 = 2000$ tenge.
## Inverse
4 workers do a job in 6 days, so 8 workers do it in 3 days.
## Scale 1 : 100 000
1 cm on the map is $100\\,000$ cm $= 1$ km in reality.
""", [
                q("Speed and travel time for a fixed distance are…", "inversely proportional",
                  "directly proportional", "not related"),
                q("On a map with scale 1 : 50 000, 4 cm is…", "2 km", "20 km", "200 m"),
                q("5 notebooks cost 750 tenge. 8 notebooks cost…", "1 200 tenge", "1 000 tenge", "1 500 tenge"),
            ]),
        ], [
            ("Solve the proportion 7 : x = 21 : 9.", "3", "Use a·d = b·c."),
            ("A car goes 240 km in 3 hours. How many km will it go in 5 hours at the same speed?", "400",
             "Direct proportion."),
            ("6 pumps empty a pool in 10 hours. How many hours will 4 pumps need?", "15", "Inverse proportion."),
        ]),

        topic("Integers", "Positive and negative numbers, opposites, absolute value and comparing", [
            lesson("Negative numbers on the number line", """
Integer — …, −2, −1, 0, 1, 2, …
Opposite numbers — differ only by the sign: 5 and −5
Absolute value — the distance from 0: |−7| = 7
""", """
## The number line
Numbers to the right are greater. So $-2 > -5$ and every positive number is greater than every negative one.
## Absolute value
$$|6| = 6, \\quad |-6| = 6, \\quad |0| = 0$$
""", [
                q("Which is greater: −3 or −8?", "−3", "−8", "They are equal"),
                q("|−12| = ?", "12", "−12", "0"),
                q("The opposite of −4 is…", "4", "−4", "1/4"),
            ]),
            lesson("Using negative numbers", """
Temperature, height and money — real situations with negative numbers
""", """
## Examples
- $-5^\\circ\\text{C}$ is 5 degrees below zero.
- A debt of 300 tenge can be written as $-300$.
- From $-3^\\circ$ to $4^\\circ$ the temperature rose by $7^\\circ$.
""", [
                q("It was −6°C, then it became 2°C warmer. Now it is…", "−4°C", "−8°C", "4°C"),
                q("How many integers are between −3 and 3 (not including them)?", "5", "6", "7"),
                q("Order from smallest: 2, −5, 0, −1.", "−5, −1, 0, 2", "−1, −5, 0, 2", "0, −1, 2, −5"),
            ]),
        ], [
            ("Find |−15| + |9|.", "24", "Absolute value is never negative."),
            ("How many integers x satisfy |x| < 4?", "7", "From −3 to 3."),
            ("The temperature at night was −11°C, at noon 5°C. By how many degrees did it rise?", "16",
             "Find 5 − (−11)."),
        ]),

        topic("Operations with integers", "Adding, subtracting, multiplying and dividing positive and negative numbers", [
            lesson("Adding and subtracting", """
Same signs — add the absolute values and keep the sign
Different signs — subtract the smaller absolute value, take the sign of the larger
""", """
## Rules
$$-4 + (-6) = -10, \\qquad -9 + 4 = -5, \\qquad 9 + (-4) = 5$$
Subtracting = adding the opposite:
$$3 - 8 = 3 + (-8) = -5, \\qquad -2 - (-7) = -2 + 7 = 5$$
""", [
                q("−7 + 3 = ?", "−4", "4", "−10"),
                q("5 − 12 = ?", "−7", "7", "17"),
                q("−3 − (−10) = ?", "7", "−13", "−7"),
            ]),
            lesson("Multiplying and dividing", """
Same signs — the result is positive
Different signs — the result is negative
""", """
## Sign rules
$$(-3) \\cdot (-5) = 15, \\qquad (-3) \\cdot 5 = -15, \\qquad (-20) : (-4) = 5$$
An even number of minus signs gives plus: $(-1)^4 = 1$, an odd number gives minus: $(-1)^3 = -1$.
""", [
                q("(−6) · (−7) = ?", "42", "−42", "−13"),
                q("(−48) : 6 = ?", "−8", "8", "−42"),
                q("(−2)³ = ?", "−8", "8", "−6"),
            ]),
        ], [
            ("Calculate −15 + 8 − (−4).", "-3", "−15 + 8 = −7, then add 4."),
            ("Calculate (−3) · 4 − (−24) : 6.", "-8", "−12 − (−4)."),
            ("Calculate (−1)¹⁰¹ + (−2)⁴.", "15", "An odd power of −1 is −1."),
        ]),

        topic("Coordinate plane", "Axes, coordinates of points and quadrants", [
            lesson("Coordinates of a point", """
x-axis — the horizontal axis; y-axis — the vertical axis
Origin — the point O(0; 0)
Coordinates — the pair (x; y) that shows where a point is
""", """
## Reading coordinates
To get to $A(3; -2)$: from the origin go 3 to the right, then 2 down.
- Points on the x-axis have $y = 0$.
- Points on the y-axis have $x = 0$.
""", [
                q("Point (0; 5) lies on…", "the y-axis", "the x-axis", "neither axis"),
                q("Go 4 left and 1 up from the origin. The point is…", "(−4; 1)", "(1; −4)", "(4; −1)"),
                q("The x-coordinate of B(−2; 7) is…", "−2", "7", "5"),
            ]),
            lesson("Quadrants and symmetry", """
Quadrant — one of the four parts the axes split the plane into
Symmetric point — the 'mirror' point
""", """
## Signs in quadrants
- I: $(+; +)$, II: $(-; +)$, III: $(-; -)$, IV: $(+; -)$
## Symmetry
- About the x-axis: $(x; y) \\to (x; -y)$
- About the y-axis: $(x; y) \\to (-x; y)$
- About the origin: $(x; y) \\to (-x; -y)$
""", [
                q("Point (−3; −8) is in quadrant…", "III", "II", "IV"),
                q("The point symmetric to (2; 5) about the y-axis is…", "(−2; 5)", "(2; −5)", "(−2; −5)"),
                q("In which quadrant are both coordinates positive?", "I", "II", "III"),
            ]),
        ], [
            ("A rectangle has vertices (1; 1), (6; 1), (6; 4), (1; 4). Find its area.", "15", "The sides are 5 and 3."),
            ("Point M is symmetric to (−4; 9) about the origin. Find the sum of its coordinates.", "-5",
             "M = (4; −9)."),
            ("Find the distance between (−3; 2) and (5; 2).", "8", "The points have the same y."),
        ]),

        topic("Expressions and brackets", "Letters for numbers, opening brackets and like terms", [
            lesson("Expressions with letters", """
Variable — a letter that stands for a number
Value of an expression — the number we get after putting in the numbers
""", """
## Substituting values
If $a = 3$, then $5a - 2 = 5 \\cdot 3 - 2 = 13$.
## Writing expressions
- "x more than 4": $x + 4$
- "three times y": $3y$
""", [
                q("Find 2x + 7 when x = −3.", "1", "−13", "13"),
                q("'5 less than twice n' is…", "2n − 5", "5 − 2n", "2(n − 5)"),
                q("Find a² − b when a = 4, b = 6.", "10", "2", "−2"),
            ]),
            lesson("Brackets and like terms", """
Like terms — terms with the same letter part: 3x and −5x
Coefficient — the number in front of the letter
""", """
## Opening brackets
$$-(a - b) = -a + b, \\qquad 3(2x - 5) = 6x - 15$$
## Collecting like terms
$$4x + 7 - x - 2 = 3x + 5$$
""", [
                q("Simplify 5a − 2a + a.", "4a", "2a", "3a"),
                q("Open the brackets: −(3 − y).", "−3 + y", "−3 − y", "3 − y"),
                q("Simplify 2(x + 4) − 3x.", "8 − x", "−x + 4", "5x + 8"),
            ]),
        ], [
            ("Find the value of 3(a − 2) − a when a = 10.", "14", "Simplify first: 2a − 6."),
            ("Simplify 7x − 2(3x − 4) and find its value when x = 5.", "13", "x + 8."),
            ("The coefficient of x in 4(2x − 1) − 3(x + 5) is…", "5", "8x − 3x."),
        ]),

        topic("Equations", "Solving equations with one unknown and word problems", [
            lesson("Solving equations", """
Equation — an equality with an unknown
Root — the value of the unknown that makes the equality true
""", """
## Moving terms
Move a term to the other side and change its sign:
$$5x - 3 = 2x + 9$$
$$5x - 2x = 9 + 3$$
$$3x = 12 \\Rightarrow x = 4$$
""", [
                q("Solve 3x + 4 = 19.", "5", "7.7", "15"),
                q("Solve 7 − x = 10.", "−3", "3", "17"),
                q("Solve 2(x − 1) = x + 5.", "7", "3", "6"),
            ]),
            lesson("Word problems", """
Unknown — what we mark with x
Model — the equation built from the text
""", """
## Steps
1. Choose what is $x$.
2. Write the other quantities with $x$.
3. Build an equation and solve it.
Example: two numbers add up to 50, one is 8 more than the other: $x + (x + 8) = 50$, so $x = 21$.
""", [
                q("A number times 4, plus 6, is 30. The number is…", "6", "9", "24"),
                q("Ali is 3 times older than his brother. Together they are 24. Ali is…", "18", "6", "21"),
                q("The perimeter of a square is 52. Its side is…", "13", "26", "48"),
            ]),
        ], [
            ("Solve 4x − 7 = 2x + 11.", "9", "Move x-terms to the left."),
            ("Solve 3(2x − 1) − 2(x + 4) = 9.", "5", "6x − 3 − 2x − 8 = 9."),
            ("A pen costs 150 tenge more than a pencil. 2 pens and 3 pencils cost 1 300 tenge. "
             "How much does a pencil cost?", "200", "2(x + 150) + 3x = 1 300."),
        ]),

        topic("Inequalities", "Number inequalities and solving simple linear inequalities", [
            lesson("Inequalities and the number line", """
Inequality — a statement with <, >, ≤ or ≥
Solution set — all numbers that make the inequality true
""", """
## On the number line
$x > 2$: all numbers to the right of 2, 2 itself not included (empty circle).
$x \\le -1$: $-1$ and everything to the left (filled circle).
""", [
                q("Is 3 a solution of x ≥ 3?", "Yes", "No", "Can't tell"),
                q("The largest integer with x < 5 is…", "4", "5", "6"),
                q("Which number satisfies −2 < x ≤ 1?", "0", "−2", "2"),
            ]),
            lesson("Solving linear inequalities", """
Sign flip — multiplying or dividing by a negative number reverses the inequality
""", """
## Like an equation, with one extra rule
$$3x - 4 < 11 \\Rightarrow 3x < 15 \\Rightarrow x < 5$$
$$-2x \\ge 8 \\Rightarrow x \\le -4 \\quad (\\text{divided by } -2, \\text{ the sign flipped})$$
""", [
                q("Solve 2x + 1 > 9.", "x > 4", "x < 4", "x > 5"),
                q("Solve −3x < 12.", "x > −4", "x < −4", "x > 4"),
                q("How many natural numbers satisfy x ≤ 3?", "3", "4", "infinitely many"),
            ]),
        ], [
            ("Find the smallest integer x with 5x − 2 > 13.", "4", "x > 3."),
            ("Find the largest integer x with 7 − 2x ≥ 1.", "3", "x ≤ 3."),
            ("How many integers satisfy −3 < 2x + 1 ≤ 7?", "5", "−2 < x ≤ 3."),
        ]),

        topic("Circle and circumference", "Radius, diameter, the number π, circumference and area of a circle", [
            lesson("Circumference", """
Radius — from the center to the circle
Diameter — through the center, d = 2r
π (pi) — the ratio of circumference to diameter, about 3.14
""", """
## Formula
$$C = 2\\pi r = \\pi d$$
With $r = 5$ cm: $C = 2 \\cdot 3.14 \\cdot 5 = 31.4$ cm.
""", [
                q("The diameter is 12 cm. The radius is…", "6 cm", "24 cm", "3 cm"),
                q("Circumference with d = 10 (π ≈ 3.14)?", "31.4", "15.7", "314"),
                q("π is approximately…", "3.14", "2.71", "1.41"),
            ]),
            lesson("Area of a circle", """
Disk — the circle together with the inside
""", """
## Formula
$$S = \\pi r^2$$
With $r = 3$: $S = 3.14 \\cdot 9 = 28.26$.
If the radius doubles, the area grows **4 times**.
""", [
                q("Area with r = 10 (π ≈ 3.14)?", "314", "62.8", "31.4"),
                q("The radius tripled. The area grew…", "9 times", "3 times", "6 times"),
                q("Area of a semicircle with r = 2 (π ≈ 3.14)?", "6.28", "12.56", "3.14"),
            ]),
        ], [
            ("Find the circumference of a circle with radius 4 (use π = 3.14).", "25.12", "C = 2πr."),
            ("Find the area of a circle with diameter 20 (use π = 3.14).", "314", "r = 10."),
            ("A wheel with radius 0.5 m made 100 turns. What distance did it cover in m (use π = 3.14)?", "314",
             "One turn = one circumference."),
        ]),

        topic("Data and statistics", "Mean, median, mode, range and charts", [
            lesson("Mean, median and mode", """
Mean — the sum of the values divided by their number
Median — the middle value of the sorted data
Mode — the value that appears most often
""", """
## Example: 3, 7, 7, 8, 10
- Mean: $(3 + 7 + 7 + 8 + 10) : 5 = 7$
- Median: $7$ (the middle one)
- Mode: $7$
With an even number of values the median is the mean of the two middle ones.
""", [
                q("Mean of 4, 6, 11?", "7", "6", "21"),
                q("Median of 2, 9, 4, 1, 8?", "4", "9", "4.8"),
                q("Mode of 5, 3, 5, 2, 3, 5?", "5", "3", "2"),
            ]),
            lesson("Range and charts", """
Range — the difference between the largest and the smallest value
Bar chart — shows amounts with bars
Pie chart — shows parts of a whole
""", """
## Range
For $12, 18, 9, 21$: range $= 21 - 9 = 12$.
## Pie charts
A whole circle is $360^\\circ$; 25% of the data is a sector of $90^\\circ$.
""", [
                q("Range of 15, 4, 22, 9?", "18", "22", "11"),
                q("On a pie chart 50% is a sector of…", "180°", "90°", "50°"),
                q("Which chart best shows parts of a whole?", "Pie chart", "Line chart", "Table"),
            ]),
        ], [
            ("Find the mean of 12, 15, 18, 20, 25.", "18", "Sum 90, five values."),
            ("Find the median of 3, 8, 1, 9, 6, 4.", "5", "Sorted: 1, 3, 4, 6, 8, 9."),
            ("The mean of four numbers is 10. Three of them are 8, 9 and 15. Find the fourth.", "8",
             "The sum must be 40."),
        ]),
    ],
}
