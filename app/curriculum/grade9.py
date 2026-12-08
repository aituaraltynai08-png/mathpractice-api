from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Quadratic inequalities, systems of equations, progressions, trigonometry, combinatorics and "
             "probability, vectors, the law of sines and cosines and angles in a circle.",
    "topics": [
        topic("Quadratic inequalities", "Solving ax² + bx + c > 0 with a parabola and the interval method", [
            lesson("Using the parabola", """
Quadratic inequality — ax² + bx + c > 0 (or <, ≥, ≤)
Zeros — the roots of ax² + bx + c = 0
""", """
## Method
1. Find the zeros. 2. Sketch the parabola. 3. Read where it is above or below the x-axis.
$$x^2 - 5x + 6 < 0: \\quad x_1 = 2, x_2 = 3, \\quad x \\in (2; 3)$$
Branches up: the parabola is **below** the axis between the zeros.
""", [
                q("Solve x² − 4 < 0.", "(−2; 2)", "x < 2", "x > ±2"),
                q("Solve x² − 1 > 0.", "x < −1 or x > 1", "(−1; 1)", "x > 1"),
                q("Solve x² + 1 > 0.", "any x", "no solutions", "x > −1"),
            ]),
            lesson("Interval method", """
Interval method — mark the zeros and find the sign of the expression on each interval
""", """
## Example
$$(x - 1)(x + 3) \\ge 0$$
Zeros $-3$ and $1$. Signs on the intervals: $+, -, +$.
Answer: $x \\le -3$ or $x \\ge 1$.
""", [
                q("Solve (x − 2)(x − 5) ≤ 0.", "[2; 5]", "(2; 5)", "x ≤ 2 or x ≥ 5"),
                q("Solve x(x + 4) > 0.", "x < −4 or x > 0", "(−4; 0)", "x > 0"),
                q("How many integers satisfy x² ≤ 9?", "7", "6", "4"),
            ]),
        ], [
            ("How many integers satisfy x² − 5x + 4 < 0?", "2", "Solution (1; 4): 2 and 3.", "x^2 - 5*x + 4"),
            ("Find the largest integer solution of x² − 2x − 15 ≤ 0.", "5", "Zeros −3 and 5."),
            ("Find the sum of integer solutions of x² + x − 6 < 0.", "-2", "Solution (−3; 2): −2, −1, 0, 1."),
        ]),

        topic("Systems of non-linear equations", "Substitution and elimination for systems with x² and xy", [
            lesson("Substitution", """
Non-linear system — at least one equation has x², xy, etc.
""", """
## Example
$$\\begin{cases} x + y = 5 \\\\ xy = 6 \\end{cases} \\Rightarrow y = 5 - x, \\ x(5 - x) = 6$$
$$x^2 - 5x + 6 = 0 \\Rightarrow (2; 3), (3; 2)$$
""", [
                q("Solve x + y = 7, xy = 12. Possible x?", "3 or 4", "only 3", "2 or 6"),
                q("Solve y = x², y = 4. Possible x?", "±2", "2", "4"),
                q("Solve y = x + 1, x² + y = 7. Positive x?", "2", "3", "1"),
            ]),
            lesson("Graphical meaning", """
Graphical method — the solutions are the intersection points of the graphs
""", """
## Line and circle
$x^2 + y^2 = 25$ is a circle with center $(0; 0)$ and radius $5$.
The line $y = 3$ crosses it where $x^2 = 16$: points $(-4; 3)$ and $(4; 3)$.
A line can cross a circle in 0, 1 or 2 points.
""", [
                q("x² + y² = 9 is a circle with radius…", "3", "9", "81"),
                q("How many points do y = x² and y = −1 share?", "0", "1", "2"),
                q("How many solutions can a line and a parabola have at most?", "2", "1", "4"),
            ]),
        ], [
            ("Solve x + y = 8, xy = 15. Give the larger value of x.", "5", "x² − 8x + 15 = 0."),
            ("Solve x − y = 2, x² − y² = 20. Find x.", "6", "(x − y)(x + y) = 20, so x + y = 10."),
            ("Solve y = 2x, x² + y² = 45. Give the positive x.", "3", "5x² = 45."),
        ]),

        topic("Arithmetic progression", "The n-th term and the sum of the first n terms", [
            lesson("The n-th term", """
Arithmetic progression — each term is the previous one plus the same number d
Common difference d — d = a₂ − a₁
""", """
## Formula
$$a_n = a_1 + (n - 1)d$$
For $3, 7, 11, \\dots$: $d = 4$, $a_{10} = 3 + 9 \\cdot 4 = 39$.
""", [
                q("d in 10, 7, 4, … is…", "−3", "3", "7"),
                q("a₁ = 2, d = 5. a₆ = ?", "27", "32", "30"),
                q("Is 5, 9, 13, 18 an arithmetic progression?", "No", "Yes", "Can't tell"),
            ]),
            lesson("Sum of n terms", """
Sum Sₙ — the sum of the first n terms
""", """
## Formulas
$$S_n = \\frac{a_1 + a_n}{2} \\cdot n = \\frac{2a_1 + (n - 1)d}{2} \\cdot n$$
Gauss: $1 + 2 + \\dots + 100 = \\frac{1 + 100}{2} \\cdot 100 = 5050$.
""", [
                q("1 + 2 + … + 10 = ?", "55", "50", "100"),
                q("a₁ = 3, a₁₀ = 21. S₁₀ = ?", "120", "240", "210"),
                q("Sum of the first 5 odd numbers?", "25", "15", "30"),
            ]),
        ], [
            ("a₁ = 4, d = 3. Find a₂₀.", "61", "4 + 19 · 3."),
            ("Find the sum of the first 20 terms: a₁ = 1, d = 2.", "400", "a₂₀ = 39."),
            ("In an arithmetic progression a₃ = 11 and a₇ = 27. Find a₁.", "3", "4d = 16."),
        ]),

        topic("Geometric progression", "The n-th term, the sum and an infinite decreasing progression", [
            lesson("The n-th term", """
Geometric progression — each term is the previous one times the same number q
Common ratio q — q = b₂ : b₁, q ≠ 0
""", """
## Formula
$$b_n = b_1 \\cdot q^{n-1}$$
For $2, 6, 18, \\dots$: $q = 3$, $b_5 = 2 \\cdot 3^4 = 162$.
""", [
                q("q in 5, 10, 20, … is…", "2", "5", "10"),
                q("b₁ = 3, q = 2. b₄ = ?", "24", "12", "48"),
                q("q in 81, 27, 9, … is…", "1/3", "3", "−3"),
            ]),
            lesson("Sum of n terms", """
Sum Sₙ — the sum of the first n terms
Infinite decreasing progression — |q| < 1
""", """
## Formulas
$$S_n = \\frac{b_1(q^n - 1)}{q - 1}, \\qquad S = \\frac{b_1}{1 - q} \\ (|q| < 1)$$
$1 + \\frac{1}{2} + \\frac{1}{4} + \\dots = \\frac{1}{1 - 1/2} = 2$.
""", [
                q("1 + 2 + 4 + 8 + 16 = ?", "31", "32", "30"),
                q("Sum of 6 + 3 + 1.5 + … (infinite)?", "12", "9", "∞"),
                q("For which q does the infinite sum exist?", "|q| < 1", "q > 1", "q = 1"),
            ]),
        ], [
            ("b₁ = 5, q = 2. Find b₆.", "160", "5 · 2⁵."),
            ("Find the sum of the first 5 terms: b₁ = 2, q = 3.", "242", "2(3⁵ − 1)/2."),
            ("Find the sum of the infinite progression 9, 3, 1, …", "13.5", "9 : (1 − 1/3)."),
        ]),

        topic("Trigonometric identities", "Sine and cosine of any angle, basic identities and reduction formulas", [
            lesson("The unit circle", """
Unit circle — a circle with radius 1 and center at the origin
Radian — an angle measure: 180° = π
""", """
## Angle on the unit circle
A point on the unit circle for angle $\\alpha$ has coordinates $(\\cos\\alpha; \\sin\\alpha)$.
- $\\sin 90^\\circ = 1$, $\\cos 90^\\circ = 0$
- $\\sin 180^\\circ = 0$, $\\cos 180^\\circ = -1$
- Radians: $90^\\circ = \\frac{\\pi}{2}$, $60^\\circ = \\frac{\\pi}{3}$
""", [
                q("cos 180° = ?", "−1", "0", "1"),
                q("120° in radians is…", "2π/3", "3π/2", "π/3"),
                q("For an angle in quadrant II, sin is…", "positive", "negative", "zero"),
            ]),
            lesson("Basic identities", """
Main identity — sin²α + cos²α = 1
""", """
## Identities
$$\\sin^2\\alpha + \\cos^2\\alpha = 1, \\qquad \\tan\\alpha = \\frac{\\sin\\alpha}{\\cos\\alpha}$$
$$\\sin(180^\\circ - \\alpha) = \\sin\\alpha, \\qquad \\cos(180^\\circ - \\alpha) = -\\cos\\alpha$$
Example: $\\sin 150^\\circ = \\sin 30^\\circ = \\frac{1}{2}$.
""", [
                q("sin²20° + cos²20° = ?", "1", "0", "sin 40°"),
                q("sin 150° = ?", "1/2", "−1/2", "√3/2"),
                q("cos 120° = ?", "−1/2", "1/2", "−√3/2"),
            ]),
        ], [
            ("Calculate sin²35° + cos²35° + tan 45°.", "2", "1 + 1."),
            ("cos α = −0.6 and α is in quadrant II. Find sin α.", "0.8", "sin α > 0 in quadrant II."),
            ("Calculate 4 cos 120° + 2 sin 150°.", "-1", "4 · (−1/2) + 2 · 1/2."),
        ]),

        topic("Combinatorics", "The counting rule, permutations, arrangements and combinations", [
            lesson("Counting rule and permutations", """
Multiplication rule — if step 1 has m ways and step 2 has n ways, together there are m · n ways
Permutation — an ordering of all n objects: n! ways
Factorial — n! = 1 · 2 · … · n
""", """
## Examples
- 3 shirts and 4 trousers: $3 \\cdot 4 = 12$ outfits.
- 5 people in a line: $5! = 120$ ways.
- $0! = 1$
""", [
                q("4! = ?", "24", "16", "10"),
                q("2 roads from A to B and 3 from B to C. Ways from A to C?", "6", "5", "9"),
                q("In how many ways can 3 books stand on a shelf?", "6", "3", "9"),
            ]),
            lesson("Arrangements and combinations", """
Arrangement — choosing k of n where order matters
Combination — choosing k of n where order does not matter
""", """
## Formulas
$$A_n^k = \\frac{n!}{(n - k)!}, \\qquad C_n^k = \\frac{n!}{k!(n - k)!}$$
- A captain and a vice-captain out of 10: $A_{10}^2 = 90$
- Two people for a team out of 10: $C_{10}^2 = 45$
""", [
                q("C₅² = ?", "10", "20", "25"),
                q("A₆² = ?", "30", "15", "36"),
                q("How many handshakes among 6 people (each pair once)?", "15", "30", "36"),
            ]),
        ], [
            ("How many 3-digit numbers can be made from the digits 1, 2, 3, 4, 5 without repeating digits?", "60",
             "5 · 4 · 3."),
            ("In how many ways can you choose 3 students out of 8 for a trip?", "56", "C₈³."),
            ("How many two-digit numbers have both digits odd?", "25", "5 · 5."),
        ]),

        topic("Probability", "Random events, classical probability and complementary events", [
            lesson("Classical probability", """
Event — something that may happen in an experiment
Favourable outcomes — the outcomes where the event happens
Probability — favourable : all equally likely outcomes
""", """
## Formula
$$P(A) = \\frac{m}{n}$$
A die: $P(\\text{even}) = \\frac{3}{6} = \\frac{1}{2}$.
Probability is always between $0$ (impossible) and $1$ (certain).
""", [
                q("P(a 6 on one die) = ?", "1/6", "1/2", "6"),
                q("A bag has 3 red and 7 blue balls. P(red) = ?", "0.3", "0.7", "3/7"),
                q("The probability of a certain event is…", "1", "0", "0.5"),
            ]),
            lesson("Complementary events", """
Complementary event — 'not A'
""", """
## Rule
$$P(\\bar{A}) = 1 - P(A)$$
If the probability of rain is $0.3$, the probability of no rain is $0.7$.
Two coins: outcomes HH, HT, TH, TT; $P(\\text{at least one head}) = \\frac{3}{4}$.
""", [
                q("P(A) = 0.15. P(not A) = ?", "0.85", "0.15", "1.15"),
                q("Two coins. P(two tails) = ?", "1/4", "1/2", "1/3"),
                q("Two dice. P(sum = 12) = ?", "1/36", "1/12", "1/6"),
            ]),
        ], [
            ("25 tickets, 4 of them win. Find the probability of winning (as a decimal).", "0.16", "4 : 25."),
            ("A number from 1 to 20 is chosen. Find the probability that it is divisible by 5.", "0.2",
             "5, 10, 15, 20."),
            ("Two dice are thrown. Find the probability that the sum is 7. Write it as a/b.", "1/6",
             "6 good outcomes of 36."),
        ]),

        topic("Vectors", "Vectors, coordinates, adding vectors and the dot product", [
            lesson("Vectors and coordinates", """
Vector — a directed segment
Length (magnitude) — |a| = √(x² + y²)
Collinear vectors — lie on parallel lines
""", """
## Coordinates
From $A(1; 2)$ to $B(4; 6)$: $\\vec{AB} = (3; 4)$, $|\\vec{AB}| = 5$.
## Operations
$$(x_1; y_1) + (x_2; y_2) = (x_1 + x_2; y_1 + y_2), \\qquad k(x; y) = (kx; ky)$$
""", [
                q("|(6; 8)| = ?", "10", "14", "48"),
                q("(1; 3) + (2; −5) = ?", "(3; −2)", "(3; 8)", "(−1; 8)"),
                q("3 · (2; −1) = ?", "(6; −3)", "(5; 2)", "(6; 3)"),
            ]),
            lesson("Dot product", """
Dot product — a · b = x₁x₂ + y₁y₂ = |a| · |b| · cos φ
Perpendicular vectors — their dot product is 0
""", """
## Formulas
$$\\vec a \\cdot \\vec b = x_1x_2 + y_1y_2, \\qquad \\cos\\varphi = \\frac{\\vec a \\cdot \\vec b}{|\\vec a| |\\vec b|}$$
$(2; 3) \\cdot (3; -2) = 6 - 6 = 0$, so the vectors are perpendicular.
""", [
                q("(1; 2) · (3; 4) = ?", "11", "10", "(3; 8)"),
                q("For which k are (k; 2) and (4; −6) perpendicular?", "3", "−3", "12"),
                q("If a · b < 0, the angle between them is…", "obtuse", "acute", "right"),
            ]),
        ], [
            ("Find the length of the vector (5; 12).", "13", "√(25 + 144)."),
            ("Find the dot product of (3; −1) and (2; 4).", "2", "6 − 4."),
            ("Find k if (2; k) and (6; 9) are collinear.", "3", "2/6 = k/9."),
        ]),

        topic("Law of sines and cosines", "Solving any triangle", [
            lesson("Law of cosines", """
Law of cosines — c² = a² + b² − 2ab · cos C
""", """
## When two sides and the angle between them are known
$$c^2 = a^2 + b^2 - 2ab\\cos C$$
$a = 3$, $b = 5$, $C = 60^\\circ$: $c^2 = 9 + 25 - 15 = 19$, $c = \\sqrt{19}$.
With $C = 90^\\circ$ it becomes the Pythagorean theorem.
""", [
                q("a = 5, b = 8, C = 60°. c² = ?", "49", "89", "129"),
                q("If c² > a² + b², angle C is…", "obtuse", "acute", "right"),
                q("The law of cosines with C = 90° gives…", "the Pythagorean theorem", "the law of sines",
                  "the area formula"),
            ]),
            lesson("Law of sines and area", """
Law of sines — a / sin A = b / sin B = c / sin C = 2R
R — the radius of the circumscribed circle
""", """
## Law of sines
$$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$$
## Area with an angle
$$S = \\frac{1}{2}ab\\sin C$$
$a = 6$, $b = 10$, $C = 30^\\circ$: $S = 15$.
""", [
                q("a = 4, b = 7, C = 30°. S = ?", "7", "14", "28"),
                q("a = 10, A = 30°. 2R = ?", "20", "5", "10"),
                q("Which side is opposite the largest angle?", "the longest", "the shortest", "any side"),
            ]),
        ], [
            ("Find c if a = 3, b = 8 and C = 60°.", "7", "c² = 9 + 64 − 24."),
            ("Find the area of a triangle with sides 8 and 9 and the angle 30° between them.", "18", "S = ½ab sin C."),
            ("In a triangle a = 12 and A = 30°. Find the radius R of the circumscribed circle.", "12",
             "a / sin A = 2R."),
        ]),

        topic("Angles in a circle", "Central and inscribed angles, chords and tangents", [
            lesson("Central and inscribed angles", """
Central angle — its vertex is the center of the circle
Inscribed angle — its vertex is on the circle
Arc — a part of the circle
""", """
## Main rule
An inscribed angle is half of the central angle on the same arc:
$$\\angle ACB = \\frac{1}{2}\\angle AOB$$
An inscribed angle on a diameter is $90^\\circ$.
""", [
                q("A central angle is 100°. The inscribed angle on the same arc is…", "50°", "100°", "200°"),
                q("An inscribed angle on a diameter is…", "90°", "180°", "45°"),
                q("Inscribed angles on the same arc are…", "equal", "different", "supplementary"),
            ]),
            lesson("Tangents and chords", """
Tangent — a line that touches the circle at one point
Chord — a segment joining two points of the circle
""", """
## Facts
- A tangent is perpendicular to the radius at the point of contact.
- Two tangents from one point are equal.
- Crossing chords: $AE \\cdot EB = CE \\cdot ED$.
""", [
                q("The angle between a tangent and the radius to the contact point is…", "90°", "45°", "180°"),
                q("Chords cross: AE = 4, EB = 6, CE = 3. ED = ?", "8", "4.5", "2"),
                q("Tangents from P are PA = 7 and PB. PB = ?", "7", "14", "3.5"),
            ]),
        ], [
            ("An inscribed angle is 35°. Find the central angle on the same arc (degrees).", "70", "Twice as big."),
            ("The radius is 5 and a tangent segment from point P is 12. Find the distance from P to the center.", "13",
             "The radius is perpendicular to the tangent."),
            ("Two chords cross: AE = 6, EB = 4, CE = 8. Find ED.", "3", "6 · 4 = 8 · ED."),
        ]),
    ],
}
