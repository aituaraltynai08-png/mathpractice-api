from app.curriculum import lesson, q, topic

GRADE = {
    "about": "The start of algebra and geometry: linear equations and functions, powers, polynomials, "
             "factoring, triangles and parallel lines.",
    "topics": [
        topic("Linear equations", "Equations ax + b = c, equations with brackets and word problems", [
            lesson("Equations of the form ax = b", """
Linear equation — an equation of the form ax = b
Root — the number that makes the equation true
""", """
## Three cases
- $a \\ne 0$: one root $x = \\frac{b}{a}$
- $a = 0, b \\ne 0$: no roots ($0x = 5$)
- $a = 0, b = 0$: any number is a root ($0x = 0$)
""", [
                q("Solve 3x + 5 = 20.", "5", "25/3", "15"),
                q("How many roots does 0 · x = 7 have?", "None", "One", "Infinitely many"),
                q("Solve −4x = 10.", "−2.5", "2.5", "−6"),
            ]),
            lesson("Equations with brackets and fractions", """
Common denominator — multiply both sides by it to remove fractions
""", """
## Example
$$\\frac{x}{3} + \\frac{x}{2} = 5 \\quad | \\cdot 6$$
$$2x + 3x = 30 \\Rightarrow x = 6$$
## Brackets
$$4(x - 2) - (x + 1) = 6 \\Rightarrow 3x - 9 = 6 \\Rightarrow x = 5$$
""", [
                q("Solve x/4 = 3.", "12", "0.75", "7"),
                q("Solve 2(x + 3) = 5x.", "2", "−2", "3"),
                q("Solve (x − 1)/2 = (x + 2)/5.", "3", "1", "−3", why="5(x − 1) = 2(x + 2), 3x = 9."),
            ]),
        ], [
            ("Solve 3x + 5 = 20.", "5", "Subtract 5, then divide by 3."),
            ("Solve 5(x − 2) − 3(x + 1) = 7.", "10", "2x − 13 = 7."),
            ("Solve x/2 + x/3 = 10.", "12", "Multiply both sides by 6."),
        ]),

        topic("Linear function", "y = kx + b, its graph, slope and intercept", [
            lesson("The graph of y = kx + b", """
Function — a rule that gives one y for every x
Linear function — y = kx + b, its graph is a straight line
Slope k — how steep the line is
""", """
## Building the graph
Two points are enough. For $y = 2x - 4$:
- $x = 0 \\Rightarrow y = -4$
- $x = 2 \\Rightarrow y = 0$
If $k > 0$ the line goes up, if $k < 0$ it goes down, if $k = 0$ it is horizontal.
""", [
                q("For y = 3x − 1, y at x = 2 is…", "5", "6", "7"),
                q("The line y = −2x + 5 goes…", "down", "up", "horizontally"),
                q("Which line passes through (0; 0)?", "y = 4x", "y = 4x + 1", "y = 4"),
            ]),
            lesson("Intercepts and parallel lines", """
y-intercept — the point (0; b)
Root of the function — the x where y = 0
Parallel lines — the same k and different b
""", """
## Where the line crosses the axes
$y = 2x - 4$: with the y-axis at $(0; -4)$, with the x-axis at $2x - 4 = 0$, $x = 2$.
## Parallel lines
$y = 3x + 1$ and $y = 3x - 7$ are parallel: both have $k = 3$.
""", [
                q("Where does y = 5x + 3 cross the y-axis?", "(0; 3)", "(3; 0)", "(0; 5)"),
                q("The root of y = 2x + 8 is…", "−4", "4", "8"),
                q("Which line is parallel to y = −x + 2?", "y = −x − 5", "y = x + 2", "y = 2x − 1"),
            ]),
        ], [
            ("Find the root of y = 2x − 4.", "2", "Set y = 0.", "2*x - 4"),
            ("The line y = kx + 3 passes through (2; 11). Find k.", "4", "11 = 2k + 3."),
            ("Lines y = 3x − 1 and y = −x + 7 intersect. Find the x-coordinate of the point.", "2",
             "Set 3x − 1 = −x + 7."),
        ]),

        topic("Systems of linear equations", "Two equations with two unknowns: substitution and elimination", [
            lesson("Substitution", """
System — several equations that must be true together
Solution — a pair (x; y) that fits every equation
""", """
## Method
Express one variable from one equation and put it into the other.
$$\\begin{cases} y = x + 1 \\\\ 2x + y = 7 \\end{cases} \\Rightarrow 2x + x + 1 = 7 \\Rightarrow x = 2, \\ y = 3$$
""", [
                q("Solve: y = 2x, x + y = 9. Find x.", "3", "6", "4.5"),
                q("Is (1; 4) a solution of x + y = 5, y − x = 3?", "Yes", "No", "Only of the first"),
                q("Solve: x = y + 2, x + y = 10. Find y.", "4", "6", "8"),
            ]),
            lesson("Elimination", """
Elimination (addition method) — add or subtract the equations so one variable disappears
""", """
## Example
$$\\begin{cases} x + y = 10 \\\\ x - y = 4 \\end{cases}$$
Add the equations: $2x = 14$, $x = 7$, then $y = 3$.
If the lines are parallel, the system has **no** solutions.
""", [
                q("Solve: x + y = 8, x − y = 2. Find x.", "5", "3", "6"),
                q("Solve: 2x + y = 11, x − y = 1. Find y.", "3", "4", "2"),
                q("How many solutions has: y = 2x + 1, y = 2x − 3?", "None", "One", "Infinitely many"),
            ]),
        ], [
            ("Solve the system x + y = 12, x − y = 4. Find x.", "8", "Add the equations."),
            ("Solve the system 3x + 2y = 16, x − y = 2. Find y.", "2", "x = y + 2."),
            ("2 notebooks and 3 pens cost 700 tenge; 1 notebook and 1 pen cost 300 tenge. "
             "How much is one pen?", "100", "Multiply the second equation by 2."),
        ]),

        topic("Powers", "Powers with a natural exponent and their properties", [
            lesson("What a power is", """
Power aⁿ — the product of n equal factors a
Base — the repeated factor a
Exponent — how many times it is repeated, n
""", """
## Definition
$$a^n = \\underbrace{a \\cdot a \\cdot \\ldots \\cdot a}_{n}$$
- $2^5 = 32$, $(-3)^2 = 9$, $-3^2 = -9$
- $a^1 = a$, $a^0 = 1$ (for $a \\ne 0$)
""", [
                q("3⁴ = ?", "81", "12", "64"),
                q("(−2)⁵ = ?", "−32", "32", "−10"),
                q("7⁰ = ?", "1", "0", "7"),
            ]),
            lesson("Properties of powers", """
Same base — powers with the same base can be multiplied and divided easily
""", """
## Rules
$$a^m \\cdot a^n = a^{m+n}, \\qquad a^m : a^n = a^{m-n}, \\qquad (a^m)^n = a^{mn}$$
$$(ab)^n = a^n b^n$$
Example: $\\frac{2^{10}}{2^7} = 2^3 = 8$.
""", [
                q("x³ · x⁵ = ?", "x⁸", "x¹⁵", "2x⁸"),
                q("(a²)⁴ = ?", "a⁸", "a⁶", "a¹⁶"),
                q("5⁹ : 5⁷ = ?", "25", "5", "125"),
            ]),
        ], [
            ("Calculate 2⁵ + 3³.", "59", "32 + 27."),
            ("Calculate 3¹⁰ : 3⁸ · 2³.", "72", "3² · 8."),
            ("Calculate (2³)² : 2⁴.", "4", "(2³)² = 2⁶."),
        ]),

        topic("Monomials and polynomials", "Standard form, adding, subtracting and multiplying polynomials", [
            lesson("Monomials", """
Monomial — a product of numbers and letters: 3x²y
Coefficient — the number part of a monomial
Degree of a monomial — the sum of the exponents of the letters
""", """
## Standard form
$$2x \\cdot 5xy \\cdot (-y) = -10x^2y^2$$
The degree of $-10x^2y^2$ is $2 + 2 = 4$.
""", [
                q("Write 3a · 4a² in standard form.", "12a³", "7a³", "12a²"),
                q("The degree of 5x³y is…", "4", "3", "5"),
                q("The coefficient of −x²y is…", "−1", "1", "2"),
            ]),
            lesson("Operations with polynomials", """
Polynomial — a sum of monomials
Like terms — monomials with the same letter part
""", """
## Adding and subtracting
$$(3x^2 + 2x) - (x^2 - 5x) = 2x^2 + 7x$$
## Multiplying: every term by every term
$$(x + 3)(x - 2) = x^2 - 2x + 3x - 6 = x^2 + x - 6$$
""", [
                q("(2x + 1) + (3x − 4) = ?", "5x − 3", "5x + 3", "6x − 4"),
                q("x(x − 4) = ?", "x² − 4x", "x² − 4", "2x − 4"),
                q("(x + 1)(x + 5) = ?", "x² + 6x + 5", "x² + 5", "x² + 5x + 6"),
            ]),
        ], [
            ("Simplify (4x² − 3x + 1) − (x² − 3x − 2) and find its value at x = 1.", "6", "3x² + 3."),
            ("Expand (x + 4)(x − 3). What is the coefficient of x?", "1", "−3x + 4x."),
            ("Expand (2x − 1)(x + 3) and find its value at x = 2.", "15", "2x² + 5x − 3."),
        ]),

        topic("Special products", "Square of a sum and difference, difference of squares", [
            lesson("Square of a sum and difference", """
Square of a sum — (a + b)² = a² + 2ab + b²
Square of a difference — (a − b)² = a² − 2ab + b²
""", """
## Formulas
$$(a + b)^2 = a^2 + 2ab + b^2$$
$$(a - b)^2 = a^2 - 2ab + b^2$$
Mental math: $51^2 = (50 + 1)^2 = 2500 + 100 + 1 = 2601$.
""", [
                q("(x + 3)² = ?", "x² + 6x + 9", "x² + 9", "x² + 3x + 9"),
                q("(2a − 1)² = ?", "4a² − 4a + 1", "4a² − 1", "2a² − 4a + 1"),
                q("99² = ?", "9801", "9810", "9901"),
            ]),
            lesson("Difference of squares", """
Difference of squares — a² − b² = (a − b)(a + b)
""", """
## Formula
$$(a - b)(a + b) = a^2 - b^2$$
- $(x - 5)(x + 5) = x^2 - 25$
- $48 \\cdot 52 = (50 - 2)(50 + 2) = 2500 - 4 = 2496$
""", [
                q("(y − 7)(y + 7) = ?", "y² − 49", "y² + 49", "y² − 14y + 49"),
                q("31 · 29 = ?", "899", "901", "900"),
                q("Factor x² − 16.", "(x − 4)(x + 4)", "(x − 4)²", "(x − 8)(x + 8)"),
            ]),
        ], [
            ("Calculate 102² using a formula.", "10404", "(100 + 2)²."),
            ("Calculate 67² − 33².", "3400", "(67 − 33)(67 + 33)."),
            ("Simplify (x + 2)² − (x − 2)² and find its value at x = 5.", "40", "It equals 8x."),
        ]),

        topic("Factoring", "Common factor, grouping and formulas", [
            lesson("Taking out the common factor", """
Factoring — writing a polynomial as a product
Common factor — a factor that every term has
""", """
## Examples
$$6x^2 - 9x = 3x(2x - 3)$$
$$5a^3 + 10a^2 = 5a^2(a + 2)$$
Check by multiplying back.
""", [
                q("Factor 4x + 12.", "4(x + 3)", "4(x + 12)", "2(2x + 3)"),
                q("Factor x² − 7x.", "x(x − 7)", "x(x − 7x)", "7(x − 1)"),
                q("Factor 9a²b − 3ab.", "3ab(3a − 1)", "3a(3ab − b)", "ab(9a − 3b)"),
            ]),
            lesson("Grouping and formulas", """
Grouping — split the terms into groups with common factors
""", """
## Grouping
$$ax + ay + 3x + 3y = a(x + y) + 3(x + y) = (x + y)(a + 3)$$
## Formulas backwards
$$x^2 - 10x + 25 = (x - 5)^2, \\qquad 9 - y^2 = (3 - y)(3 + y)$$
""", [
                q("Factor x² + 6x + 9.", "(x + 3)²", "(x + 9)²", "(x + 3)(x − 3)"),
                q("Factor ab + 2a + 5b + 10.", "(a + 5)(b + 2)", "(a + 2)(b + 5)", "(ab + 10)(2 + 5)"),
                q("Factor 25 − m².", "(5 − m)(5 + m)", "(5 − m)²", "(25 − m)(1 + m)"),
            ]),
        ], [
            ("Factor x² − 9 and find the value at x = 103 smartly.", "10600", "(103 − 3)(103 + 3) = 100 · 106."),
            ("Solve x² − 5x = 0. Give the larger root.", "5", "x(x − 5) = 0."),
            ("Solve x² − 49 = 0. Give the positive root.", "7", "(x − 7)(x + 7) = 0."),
        ]),

        topic("Triangles", "Kinds of triangles, angle sum and congruence", [
            lesson("Kinds of triangles", """
Isosceles triangle — two equal sides; the base angles are equal
Equilateral triangle — all sides equal, every angle is 60°
Right triangle — has a 90° angle
Exterior angle — equals the sum of the two non-adjacent interior angles
""", """
## Angle sum
$$\\angle A + \\angle B + \\angle C = 180^\\circ$$
In an isosceles triangle with the top angle $40^\\circ$ each base angle is $(180 - 40) : 2 = 70^\\circ$.
""", [
                q("Each angle of an equilateral triangle is…", "60°", "90°", "45°"),
                q("An isosceles triangle has a base angle of 50°. The top angle is…", "80°", "50°", "100°"),
                q("An exterior angle at C equals 120°, ∠A = 70°. ∠B = ?", "50°", "60°", "110°"),
            ]),
            lesson("Congruent triangles", """
Congruent triangles — equal in shape and size
SAS — two sides and the angle between them
ASA — a side and the two angles next to it
SSS — three sides
""", """
## Three tests
If two triangles have
- two sides and the angle between them equal (**SAS**), or
- a side and the two angles next to it equal (**ASA**), or
- three sides equal (**SSS**),

then the triangles are congruent, and all their matching parts are equal.
""", [
                q("Three pairs of equal sides prove congruence by…", "SSS", "SAS", "ASA"),
                q("Equal: AB = DE, ∠B = ∠E, BC = EF. The test is…", "SAS", "ASA", "SSS"),
                q("In congruent triangles matching angles are…", "equal", "different", "supplementary"),
            ]),
        ], [
            ("Two angles of a triangle are 47° and 68°. Find the third angle in degrees.", "65", "180 − 47 − 68."),
            ("The top angle of an isosceles triangle is 36°. Find a base angle in degrees.", "72", "(180 − 36) : 2."),
            ("The perimeter of an isosceles triangle is 32 cm and its base is 10 cm. Find a side in cm.", "11",
             "(32 − 10) : 2."),
        ]),

        topic("Parallel lines", "Angles formed by a transversal and tests for parallel lines", [
            lesson("Angles with a transversal", """
Transversal — a line that crosses two other lines
Alternate angles — on opposite sides of the transversal, between the lines
Corresponding angles — in the same position at each crossing
Co-interior angles — on the same side, between the lines
""", """
## If the lines are parallel
- alternate angles are **equal**
- corresponding angles are **equal**
- co-interior angles add up to $180^\\circ$
""", [
                q("Alternate angles at parallel lines are…", "equal", "add up to 180°", "add up to 90°"),
                q("One co-interior angle is 65°. The other is…", "115°", "65°", "25°"),
                q("A corresponding angle is 72°. Its pair is…", "72°", "108°", "18°"),
            ]),
            lesson("Proving lines are parallel", """
Parallel lines — lines in a plane that never meet
""", """
## Tests
Two lines are parallel if, at a transversal,
- alternate angles are equal, or
- corresponding angles are equal, or
- co-interior angles add up to $180^\\circ$.
""", [
                q("Co-interior angles are 100° and 80°. The lines are…", "parallel", "not parallel", "perpendicular"),
                q("Alternate angles are 40° and 50°. The lines are…", "not parallel", "parallel",
                  "the same line"),
                q("Two lines perpendicular to the same line are…", "parallel", "perpendicular", "crossing"),
            ]),
        ], [
            ("Lines a ∥ b, a transversal makes an angle of 48° with a. Find the co-interior angle at b (degrees).",
             "132", "They add up to 180°."),
            ("Two co-interior angles at parallel lines are in the ratio 1 : 2. Find the smaller one (degrees).", "60",
             "180 : 3."),
            ("At parallel lines one angle is 4 times another co-interior one. Find the larger angle (degrees).",
             "144", "x + 4x = 180."),
        ]),

        topic("Statistics", "Frequency tables, mean, median, mode and range of data", [
            lesson("Frequency tables", """
Frequency — how many times a value appears
Relative frequency — frequency divided by the number of values
""", """
## Example: marks 5, 4, 5, 3, 4, 5
- mark 3 appears 1 time, mark 4 — 2 times, mark 5 — 3 times
The frequencies are $1, 2, 3$. The relative frequency of mark 5 is $3 : 6 = 0.5 = 50\\%$.
""", [
                q("In 2, 3, 3, 3, 5 the frequency of 3 is…", "3", "1", "5"),
                q("Relative frequency of 'heads' in 20 tosses with 8 heads?", "0.4", "0.8", "8"),
                q("The sum of all relative frequencies is…", "1", "100", "0"),
            ]),
            lesson("Measures of center", """
Mean — sum : count
Median — the middle of the sorted data
Mode — the most frequent value
Range — max − min
""", """
## Example: 2, 4, 4, 5, 10
- Mean: $25 : 5 = 5$
- Median: $4$, mode: $4$, range: $10 - 2 = 8$
The mean is pulled up by the big value 10; the median is not.
""", [
                q("Mean of 3, 5, 10?", "6", "5", "18"),
                q("Median of 1, 4, 6, 8?", "5", "4", "6"),
                q("Range of 7, 2, 12, 5?", "10", "12", "5"),
            ]),
        ], [
            ("Find the mean of 6, 8, 10, 12, 14.", "10", "Sum 50."),
            ("Find the median of 11, 3, 7, 15, 9, 5.", "8", "Sorted: 3, 5, 7, 9, 11, 15."),
            ("The mean of 5 marks is 4. Four of them are 5, 3, 4, 3. Find the fifth mark.", "5", "The sum is 20."),
        ]),
    ],
}
