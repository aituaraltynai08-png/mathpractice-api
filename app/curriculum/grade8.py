from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Square roots, quadratic equations and the parabola, algebraic fractions, inequalities, "
             "quadrilaterals, areas, the Pythagorean theorem and trigonometry of a right triangle.",
    "topics": [
        topic("Square roots", "Arithmetic square root, its properties and simplifying roots", [
            lesson("Arithmetic square root", """
Square root of a — a non-negative number whose square is a
Radicand — the number under the root sign
Irrational number — cannot be written as a fraction, e.g. √2
""", """
## Definition
$$\\sqrt{a} = b \\iff b \\ge 0 \\text{ and } b^2 = a$$
- $\\sqrt{49} = 7$, $\\sqrt{0.25} = 0.5$
- $\\sqrt{-4}$ does not exist among real numbers
- $\\sqrt{x^2} = |x|$
""", [
                q("√144 = ?", "12", "72", "−12"),
                q("√0.09 = ?", "0.3", "0.03", "0.9"),
                q("√((−5)²) = ?", "5", "−5", "25"),
            ]),
            lesson("Properties of roots", """
Product rule — √(ab) = √a · √b for a, b ≥ 0
Quotient rule — √(a/b) = √a / √b for a ≥ 0, b > 0
""", """
## Simplifying
$$\\sqrt{50} = \\sqrt{25 \\cdot 2} = 5\\sqrt{2}$$
$$\\sqrt{3} \\cdot \\sqrt{12} = \\sqrt{36} = 6$$
$$\\frac{\\sqrt{72}}{\\sqrt{2}} = \\sqrt{36} = 6$$
""", [
                q("√2 · √8 = ?", "4", "√10", "16"),
                q("Simplify √75.", "5√3", "3√5", "25√3"),
                q("2√3 + 5√3 = ?", "7√3", "7√6", "10√3"),
            ]),
        ], [
            ("Calculate √81 + √16.", "13", "9 + 4."),
            ("Calculate √18 · √2.", "6", "√36."),
            ("Calculate (√7 − 1)(√7 + 1).", "6", "Difference of squares."),
        ]),

        topic("Algebraic fractions", "Reducing, adding, multiplying and dividing rational expressions", [
            lesson("Reducing algebraic fractions", """
Algebraic fraction — a fraction with letters, e.g. (x + 1)/(x − 2)
Allowed values — the denominator must not be 0
""", """
## Factor, then cancel
$$\\frac{x^2 - 9}{x + 3} = \\frac{(x - 3)(x + 3)}{x + 3} = x - 3, \\quad x \\ne -3$$
$$\\frac{6a^2b}{9ab^2} = \\frac{2a}{3b}$$
""", [
                q("Reduce (4x)/(8x²).", "1/(2x)", "2x", "1/2"),
                q("Reduce (x² − 4)/(x − 2).", "x + 2", "x − 2", "x² − 2"),
                q("For which x is 5/(x − 7) not defined?", "x = 7", "x = 0", "x = −7"),
            ]),
            lesson("Operations with algebraic fractions", """
Common denominator — like with numbers, use the LCM of the denominators
""", """
## Adding
$$\\frac{1}{x} + \\frac{2}{3x} = \\frac{3 + 2}{3x} = \\frac{5}{3x}$$
## Multiplying and dividing
$$\\frac{a}{b} \\cdot \\frac{b^2}{a^3} = \\frac{b}{a^2}, \\qquad \\frac{x}{y} : \\frac{x^2}{y} = \\frac{1}{x}$$
""", [
                q("a/5 + 2a/5 = ?", "3a/5", "3a/10", "2a²/5"),
                q("(x/3) · (6/x²) = ?", "2/x", "2x", "6/(3x)"),
                q("1/a − 1/b = ?", "(b − a)/(ab)", "0", "(a − b)/(ab)"),
            ]),
        ], [
            ("Reduce (x² − 25)/(x + 5) and find its value at x = 12.", "7", "It equals x − 5."),
            ("Simplify 3/x + 5/x and find its value at x = 4.", "2", "8/x."),
            ("Simplify (a² − 1)/(a + 1) : (a − 1) and give the result.", "1", "a² − 1 = (a − 1)(a + 1)."),
        ]),

        topic("Quadratic equations", "ax² + bx + c = 0: incomplete equations and the discriminant", [
            lesson("Incomplete quadratic equations", """
Quadratic equation — ax² + bx + c = 0, a ≠ 0
Incomplete equation — b = 0 or c = 0
""", """
## c = 0: take out x
$$x^2 - 6x = 0 \\Rightarrow x(x - 6) = 0 \\Rightarrow x = 0 \\text{ or } x = 6$$
## b = 0: isolate x²
$$x^2 - 16 = 0 \\Rightarrow x^2 = 16 \\Rightarrow x = \\pm 4$$
$x^2 = -9$ has no real roots.
""", [
                q("Roots of x² = 25?", "±5", "5", "±25"),
                q("Roots of x² + 3x = 0?", "0 and −3", "0 and 3", "only −3"),
                q("How many roots has x² + 4 = 0?", "None", "One", "Two"),
            ]),
            lesson("The discriminant formula", """
Discriminant — D = b² − 4ac
D > 0 — two roots; D = 0 — one root; D < 0 — no real roots
""", """
## Formula
$$D = b^2 - 4ac, \\qquad x = \\frac{-b \\pm \\sqrt{D}}{2a}$$
Example: $x^2 - 5x + 6 = 0$, $D = 25 - 24 = 1$, $x = \\frac{5 \\pm 1}{2}$, so $x = 2$ or $x = 3$.
""", [
                q("D for x² + 2x − 3 = 0 is…", "16", "−8", "4"),
                q("Roots of x² − 7x + 10 = 0?", "2 and 5", "−2 and −5", "1 and 10"),
                q("If D = 0 the equation has…", "one root", "two roots", "no roots"),
            ]),
        ], [
            ("Solve x² − 8x + 15 = 0. Give the larger root.", "5", "D = 4."),
            ("Solve 2x² + 3x − 2 = 0. Give the positive root.", "0.5", "D = 25, x = (−3 ± 5)/4."),
            ("A rectangle's length is 3 more than its width, the area is 40. Find the width.", "5", "x(x + 3) = 40."),
        ]),

        topic("Vieta's theorem", "Sum and product of roots, factoring a quadratic trinomial", [
            lesson("Sum and product of roots", """
Reduced quadratic equation — x² + px + q = 0 (a = 1)
Vieta's theorem — x₁ + x₂ = −p, x₁ · x₂ = q
""", """
## For x² + px + q = 0
$$x_1 + x_2 = -p, \\qquad x_1 x_2 = q$$
Guessing roots: $x^2 - 9x + 20 = 0$: the sum is $9$, the product is $20$, so $4$ and $5$.
""", [
                q("Sum of roots of x² − 11x + 24 = 0?", "11", "−11", "24"),
                q("Product of roots of x² + 3x − 10 = 0?", "−10", "10", "−3"),
                q("Roots of x² − 5x + 4 = 0?", "1 and 4", "−1 and −4", "2 and 2"),
            ]),
            lesson("Factoring a quadratic trinomial", """
Quadratic trinomial — ax² + bx + c
""", """
## If x₁ and x₂ are the roots
$$ax^2 + bx + c = a(x - x_1)(x - x_2)$$
$$x^2 - x - 6 = (x - 3)(x + 2)$$
$$2x^2 - 7x + 3 = 2(x - 3)(x - \\tfrac{1}{2}) = (x - 3)(2x - 1)$$
""", [
                q("Factor x² + 5x + 6.", "(x + 2)(x + 3)", "(x − 2)(x − 3)", "(x + 1)(x + 6)"),
                q("Factor x² − 4x − 5.", "(x − 5)(x + 1)", "(x + 5)(x − 1)", "(x − 5)(x − 1)"),
                q("One root of x² + px − 12 = 0 is 3. The other is…", "−4", "4", "−9"),
            ]),
        ], [
            ("The roots of x² − 13x + 36 = 0 are x₁ and x₂. Find x₁ + x₂.", "13", "Vieta: the sum is −p."),
            ("One root of x² + px + 18 = 0 is 2. Find the other root.", "9", "The product is 18."),
            ("For x² − 6x + 7 = 0 find x₁² + x₂².", "22", "(x₁ + x₂)² − 2x₁x₂ = 36 − 14."),
        ]),

        topic("Quadratic function", "The parabola y = ax² + bx + c, vertex and properties", [
            lesson("The parabola y = ax²", """
Parabola — the graph of a quadratic function
Vertex — the lowest or highest point of the parabola
Axis of symmetry — the vertical line through the vertex
""", """
## y = ax²
- $a > 0$: branches go up; $a < 0$: branches go down.
- The bigger $|a|$, the narrower the parabola.
- $y = x^2 + 3$ is $y = x^2$ moved 3 up; $y = (x - 2)^2$ is moved 2 right.
""", [
                q("The branches of y = −2x² go…", "down", "up", "left"),
                q("The vertex of y = (x − 4)² is…", "(4; 0)", "(−4; 0)", "(0; 4)"),
                q("The vertex of y = x² − 5 is…", "(0; −5)", "(5; 0)", "(0; 5)"),
            ]),
            lesson("Vertex of y = ax² + bx + c", """
Vertex x-coordinate — x₀ = −b / (2a)
""", """
## Finding the vertex
$$x_0 = -\\frac{b}{2a}, \\qquad y_0 = y(x_0)$$
For $y = x^2 - 4x + 3$: $x_0 = 2$, $y_0 = 4 - 8 + 3 = -1$, vertex $(2; -1)$.
Zeros: $x^2 - 4x + 3 = 0$, $x = 1$ and $x = 3$.
""", [
                q("x₀ of y = x² − 6x + 1?", "3", "−3", "6"),
                q("The least value of y = x² + 2x + 5?", "4", "5", "−1"),
                q("Zeros of y = x² − 9?", "−3 and 3", "only 3", "9"),
            ]),
        ], [
            ("Find the y-coordinate of the vertex of y = x² − 4x + 3.", "-1", "x₀ = 2.", "x^2 - 4*x + 3"),
            ("Find the larger zero of y = x² − 2x − 8.", "4", "Solve x² − 2x − 8 = 0.", "x^2 - 2*x - 8"),
            ("Find the largest value of y = −x² + 6x − 5.", "4", "The vertex is at x = 3.", "-x^2 + 6*x - 5"),
        ]),

        topic("Linear inequalities and systems", "Solving inequalities, systems and double inequalities", [
            lesson("Linear inequalities", """
Interval — a set of numbers between two ends, e.g. (2; 5]
Sign change — multiplying or dividing by a negative number flips the sign
""", """
## Example
$$5 - 2x \\le 11 \\Rightarrow -2x \\le 6 \\Rightarrow x \\ge -3$$
Answer: $[-3; +\\infty)$.
""", [
                q("Solve 3x − 2 < 7.", "x < 3", "x > 3", "x < 5/3"),
                q("Solve −x ≥ 4.", "x ≤ −4", "x ≥ −4", "x ≥ 4"),
                q("[2; 5) contains…", "2 but not 5", "5 but not 2", "both 2 and 5"),
            ]),
            lesson("Systems of inequalities", """
System of inequalities — all inequalities must hold at the same time
Intersection — the common part of the solution sets
""", """
## Example
$$\\begin{cases} x > -1 \\\\ x \\le 4 \\end{cases} \\Rightarrow x \\in (-1; 4]$$
A double inequality: $-3 < 2x + 1 < 9 \\Rightarrow -2 < x < 4$.
""", [
                q("Solve: x > 2 and x < 6.", "(2; 6)", "[2; 6]", "x > 6"),
                q("Solve: x > 5 and x < 1.", "no solutions", "(1; 5)", "x > 1"),
                q("How many integers are in (−2; 3]?", "5", "4", "6"),
            ]),
        ], [
            ("Find the smallest integer solution of 4x − 3 > 2x + 5.", "5", "x > 4."),
            ("How many integers satisfy 1 ≤ 3x − 2 < 13?", "4", "1 ≤ x < 5."),
            ("Find the sum of the integer solutions of the system x ≥ −2, x < 3.", "0", "−2 + −1 + 0 + 1 + 2."),
        ]),

        topic("Quadrilaterals", "Parallelogram, rectangle, rhombus, square and trapezoid", [
            lesson("Parallelogram and its kinds", """
Parallelogram — opposite sides are parallel
Rectangle — a parallelogram with right angles
Rhombus — a parallelogram with equal sides
Square — a rectangle and a rhombus at the same time
""", """
## Properties of a parallelogram
- opposite sides and opposite angles are equal
- the diagonals bisect each other
- neighbouring angles add up to $180^\\circ$
In a rectangle the diagonals are equal; in a rhombus they are perpendicular.
""", [
                q("One angle of a parallelogram is 70°. Its neighbour is…", "110°", "70°", "20°"),
                q("In which shape are the diagonals perpendicular?", "Rhombus", "Rectangle", "Any parallelogram"),
                q("The angles of a quadrilateral add up to…", "360°", "180°", "540°"),
            ]),
            lesson("Trapezoid", """
Trapezoid — exactly one pair of parallel sides (the bases)
Midline — joins the midpoints of the legs; it equals half the sum of the bases
Isosceles trapezoid — equal legs and equal base angles
""", """
## Midline
$$m = \\frac{a + b}{2}$$
For bases $6$ and $14$ the midline is $10$.
""", [
                q("Bases 8 and 12. The midline is…", "10", "20", "4"),
                q("The midline is 9, one base 5. The other base is…", "13", "4", "14"),
                q("In an isosceles trapezoid the base angles are…", "equal", "right", "supplementary"),
            ]),
        ], [
            ("The perimeter of a parallelogram is 50, one side is 9. Find the other side.", "16", "(50 − 18) : 2."),
            ("Two angles of a parallelogram differ by 40°. Find the larger angle (degrees).", "110",
             "x + (x + 40) = 180."),
            ("The bases of a trapezoid are 7 and 15. Find the midline.", "11", "(7 + 15) : 2."),
        ]),

        topic("Areas of polygons", "Area of a parallelogram, triangle and trapezoid", [
            lesson("Parallelogram and triangle", """
Height — the perpendicular from a vertex to the opposite side
""", """
## Formulas
$$S_{\\text{parallelogram}} = a \\cdot h, \\qquad S_{\\triangle} = \\frac{1}{2} a h$$
Right triangle with legs $a, b$: $S = \\frac{1}{2}ab$.
""", [
                q("A parallelogram has a side 8 and height 5. S = ?", "40", "20", "13"),
                q("A triangle has a side 10 and height 6. S = ?", "30", "60", "16"),
                q("Right triangle with legs 6 and 8. S = ?", "24", "48", "14"),
            ]),
            lesson("Trapezoid and rhombus", """
Diagonals of a rhombus — d₁ and d₂
""", """
## Formulas
$$S_{\\text{trapezoid}} = \\frac{a + b}{2} \\cdot h, \\qquad S_{\\text{rhombus}} = \\frac{d_1 d_2}{2}$$
Trapezoid with bases $4, 10$ and height $5$: $S = 7 \\cdot 5 = 35$.
""", [
                q("Trapezoid: bases 3 and 9, height 4. S = ?", "24", "48", "36"),
                q("Rhombus with diagonals 6 and 10. S = ?", "30", "60", "16"),
                q("A square has a diagonal 4. S = ?", "8", "16", "4"),
            ]),
        ], [
            ("Find the area of a triangle with base 14 and height 9.", "63", "S = ah/2."),
            ("Find the area of a trapezoid with bases 6 and 10 and height 7.", "56", "8 · 7."),
            ("The area of a rhombus is 48 and one diagonal is 12. Find the other diagonal.", "8", "48 = 12d/2."),
        ]),

        topic("Pythagorean theorem", "Right triangles, the theorem and its converse", [
            lesson("The theorem", """
Hypotenuse — the side opposite the right angle (the longest side)
Legs — the two sides that form the right angle
""", """
## Pythagorean theorem
$$c^2 = a^2 + b^2$$
Legs $3$ and $4$: $c = \\sqrt{9 + 16} = 5$.
Famous triples: $(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$.
""", [
                q("Legs 6 and 8. The hypotenuse is…", "10", "14", "√28"),
                q("Hypotenuse 13, a leg 5. The other leg is…", "12", "8", "√194"),
                q("The diagonal of a square with side 1 is…", "√2", "2", "1"),
            ]),
            lesson("Converse and applications", """
Converse theorem — if c² = a² + b², the triangle is right
""", """
## Is the triangle right?
Sides $7, 24, 25$: $49 + 576 = 625 = 25^2$, so yes.
## Distance between points
$$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$
""", [
                q("Is the triangle 6, 8, 11 right?", "No", "Yes", "Can't tell"),
                q("Distance between (0; 0) and (3; 4)?", "5", "7", "25"),
                q("A 10 m ladder stands 6 m from a wall. It reaches the height of…", "8 m", "4 m", "16 m"),
            ]),
        ], [
            ("Find the hypotenuse of a right triangle with legs 9 and 12.", "15", "√(81 + 144)."),
            ("Find the diagonal of a rectangle 20 × 21.", "29", "√(400 + 441)."),
            ("Find the distance between the points (1; 2) and (7; 10).", "10", "√(36 + 64)."),
        ]),

        topic("Trigonometry of a right triangle", "Sine, cosine and tangent of an acute angle", [
            lesson("Sine, cosine and tangent", """
Sine — opposite leg : hypotenuse
Cosine — adjacent leg : hypotenuse
Tangent — opposite leg : adjacent leg
""", """
## In a right triangle with angle α
$$\\sin\\alpha = \\frac{a}{c}, \\qquad \\cos\\alpha = \\frac{b}{c}, \\qquad \\tan\\alpha = \\frac{a}{b}$$
Main identity: $\\sin^2\\alpha + \\cos^2\\alpha = 1$.
""", [
                q("Legs 3 (opposite α) and 4, hypotenuse 5. sin α = ?", "0.6", "0.8", "0.75"),
                q("In the same triangle tan α = ?", "0.75", "0.6", "4/3"),
                q("If sin α = 0.6, then cos α = ?", "0.8", "0.4", "0.6"),
            ]),
            lesson("Values for 30°, 45° and 60°", """
Special angles — 30°, 45°, 60°
""", """
## Table to remember
- $\\sin 30^\\circ = \\frac{1}{2}$, $\\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$, $\\tan 30^\\circ = \\frac{\\sqrt{3}}{3}$
- $\\sin 45^\\circ = \\cos 45^\\circ = \\frac{\\sqrt{2}}{2}$, $\\tan 45^\\circ = 1$
- $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$, $\\cos 60^\\circ = \\frac{1}{2}$, $\\tan 60^\\circ = \\sqrt{3}$
The leg opposite $30^\\circ$ is half the hypotenuse.
""", [
                q("sin 30° = ?", "1/2", "√3/2", "1"),
                q("tan 45° = ?", "1", "√2/2", "0"),
                q("Hypotenuse 14, angle 30°. The leg opposite it is…", "7", "14√3", "28"),
            ]),
        ], [
            ("In a right triangle the hypotenuse is 20 and sin α = 0.35. Find the leg opposite α.", "7", "a = c · sin α."),
            ("Calculate 2 sin 30° + tan 45°.", "2", "2 · 1/2 + 1."),
            ("cos α = 0.8. Find tan α.", "0.75", "sin α = 0.6."),
        ]),
    ],
}
