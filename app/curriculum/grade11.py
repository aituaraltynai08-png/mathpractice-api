from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Roots and powers with rational exponents, exponential and logarithmic functions and equations, "
             "the integral, and solids: prisms, pyramids, cylinders, cones and spheres.",
    "topics": [
        topic("Roots and rational exponents", "n-th roots and powers with fractional exponents", [
            lesson("The n-th root", """
n-th root of a — a number whose n-th power is a
Odd root — exists for any number: ∛(−8) = −2
Even root — only for non-negative numbers
""", """
## Examples
$$\\sqrt[3]{27} = 3, \\quad \\sqrt[4]{16} = 2, \\quad \\sqrt[3]{-64} = -4$$
## Properties
$$\\sqrt[n]{ab} = \\sqrt[n]{a} \\cdot \\sqrt[n]{b}, \\qquad \\left(\\sqrt[n]{a}\\right)^n = a$$
""", [
                q("∛125 = ?", "5", "25", "15"),
                q("⁴√81 = ?", "3", "9", "27"),
                q("∛(−1000) = ?", "−10", "10", "does not exist"),
            ]),
            lesson("Rational exponents", """
Rational exponent — a^(m/n) = ⁿ√(aᵐ)
Negative exponent — a⁻ⁿ = 1/aⁿ
""", """
## Definitions
$$a^{\\frac{m}{n}} = \\sqrt[n]{a^m}, \\qquad a^{-n} = \\frac{1}{a^n}$$
$$8^{\\frac{2}{3}} = (\\sqrt[3]{8})^2 = 4, \\qquad 16^{-\\frac{1}{2}} = \\frac{1}{4}$$
All the rules of powers still work: $a^{\\frac{1}{2}} \\cdot a^{\\frac{3}{2}} = a^2$.
""", [
                q("25^(1/2) = ?", "5", "12.5", "625"),
                q("2⁻³ = ?", "1/8", "−8", "−6"),
                q("27^(2/3) = ?", "9", "18", "3"),
            ]),
        ], [
            ("Calculate ∛64 + ⁴√16.", "6", "4 + 2."),
            ("Calculate 32^(3/5).", "8", "⁵√32 = 2, then cube it."),
            ("Calculate 81^(0.25) · 9^(−0.5).", "1", "3 · 1/3."),
        ]),

        topic("Exponential function", "y = aˣ, its graph and properties", [
            lesson("The graph of y = aˣ", """
Exponential function — y = aˣ, a > 0, a ≠ 1
Asymptote — a line the graph gets closer and closer to: here y = 0
""", """
## Properties
- domain: all $x$; range: $y > 0$
- passes through $(0; 1)$
- $a > 1$: increases; $0 < a < 1$: decreases
$y = 2^x$: $2^{-1} = 0.5$, $2^0 = 1$, $2^3 = 8$.
""", [
                q("y = (1/3)ˣ is…", "decreasing", "increasing", "constant"),
                q("Every graph y = aˣ passes through…", "(0; 1)", "(1; 0)", "(0; 0)"),
                q("The range of y = 5ˣ is…", "y > 0", "all numbers", "y ≥ 1"),
            ]),
            lesson("Comparing powers", """
Monotonicity — lets us compare powers with the same base
""", """
## Rules
- if $a > 1$: $a^m > a^n \\iff m > n$
- if $0 < a < 1$: $a^m > a^n \\iff m < n$
$3^{0.5} < 3^{0.7}$, but $0.5^{2} > 0.5^{3}$.
""", [
                q("Which is greater: 2^1.5 or 2^1.2?", "2^1.5", "2^1.2", "equal"),
                q("Which is greater: 0.3² or 0.3³?", "0.3²", "0.3³", "equal"),
                q("The graph of y = 2ˣ + 3 has the asymptote…", "y = 3", "y = 0", "x = 3"),
            ]),
        ], [
            ("Find y(3) for y = 2ˣ + 1.", "9", "2³ + 1.", "2^x + 1"),
            ("Find the smallest integer x with 3ˣ > 100.", "5", "3⁴ = 81, 3⁵ = 243."),
            ("The graph of y = aˣ passes through (2; 49). Find a.", "7", "a² = 49, a > 0."),
        ]),

        topic("Exponential equations", "Same base, substitution and simple exponential inequalities", [
            lesson("Same base", """
Exponential equation — the unknown is in the exponent
""", """
## Method: make the bases equal
$$2^{x+1} = 32 = 2^5 \\Rightarrow x + 1 = 5 \\Rightarrow x = 4$$
$$9^x = 27 \\Rightarrow 3^{2x} = 3^3 \\Rightarrow x = 1.5$$
""", [
                q("Solve 3ˣ = 81.", "4", "27", "3"),
                q("Solve 5^(x−2) = 1.", "2", "0", "3"),
                q("Solve 4ˣ = 8.", "1.5", "2", "0.5"),
            ]),
            lesson("Substitution and inequalities", """
Substitution — t = aˣ, t > 0
""", """
## Example
$$4^x - 3 \\cdot 2^x - 4 = 0, \\quad t = 2^x > 0$$
$$t^2 - 3t - 4 = 0 \\Rightarrow t = 4 \\ (t = -1 \\text{ does not fit}) \\Rightarrow x = 2$$
## Inequality
$2^x > 8 \\Rightarrow x > 3$; $\\left(\\frac{1}{2}\\right)^x > 8 \\Rightarrow x < -3$.
""", [
                q("Solve 2ˣ ≤ 16.", "x ≤ 4", "x ≥ 4", "x ≤ 8"),
                q("With t = 3ˣ, which t is impossible?", "t = −2", "t = 1", "t = 9"),
                q("Solve (1/3)ˣ < 9.", "x > −2", "x < −2", "x > 2"),
            ]),
        ], [
            ("Solve 2^(3x − 1) = 32.", "2", "3x − 1 = 5."),
            ("Solve 9ˣ − 4 · 3ˣ + 3 = 0. Give the larger root.", "1", "t² − 4t + 3 = 0, t = 1 or 3."),
            ("Find the smallest integer solution of 5^(x + 1) > 125.", "3", "x + 1 > 3."),
        ]),

        topic("Logarithms", "Definition and properties of logarithms", [
            lesson("What a logarithm is", """
Logarithm logₐb — the power to which a must be raised to get b
Natural logarithm — ln x, base e ≈ 2.718
Decimal logarithm — lg x, base 10
""", """
## Definition
$$\\log_a b = c \\iff a^c = b \\quad (a > 0, a \\ne 1, b > 0)$$
- $\\log_2 8 = 3$, $\\log_{10} 1000 = 3$, $\\log_5 1 = 0$
- $a^{\\log_a b} = b$
""", [
                q("log₃ 9 = ?", "2", "3", "27"),
                q("log₂ (1/4) = ?", "−2", "2", "1/2"),
                q("lg 0.01 = ?", "−2", "2", "−1"),
            ]),
            lesson("Properties of logarithms", """
Product rule — log(xy) = log x + log y
Quotient rule — log(x/y) = log x − log y
Power rule — log(xᵏ) = k · log x
""", """
## Rules
$$\\log_a (xy) = \\log_a x + \\log_a y, \\qquad \\log_a \\frac{x}{y} = \\log_a x - \\log_a y$$
$$\\log_a x^k = k\\log_a x$$
$\\log_6 4 + \\log_6 9 = \\log_6 36 = 2$.
""", [
                q("log₂ 4 + log₂ 8 = ?", "5", "12", "log₂ 12"),
                q("log₃ 54 − log₃ 2 = ?", "3", "52", "27"),
                q("log₅ 25³ = ?", "6", "3", "15"),
            ]),
        ], [
            ("Calculate log₂ 64.", "6", "2⁶ = 64."),
            ("Calculate lg 25 + lg 4.", "2", "lg 100."),
            ("Calculate 3^(log₃ 7) + log₄ 16.", "9", "7 + 2."),
        ]),

        topic("Logarithmic equations", "Solving equations and inequalities with logarithms", [
            lesson("Simple equations", """
Allowed values — the argument of a logarithm must be positive
""", """
## Method
$$\\log_2 (x - 1) = 3 \\Rightarrow x - 1 = 2^3 \\Rightarrow x = 9$$
Always check that every argument is $> 0$.
$$\\log_3 x + \\log_3 (x - 2) = 1 \\Rightarrow x(x - 2) = 3 \\Rightarrow x = 3 \\ (x = -1 \\text{ does not fit})$$
""", [
                q("Solve log₅ x = 2.", "25", "10", "32"),
                q("Solve lg (x + 1) = 1.", "9", "10", "11"),
                q("Can the argument of a logarithm be 0?", "No", "Yes", "Only for base 10"),
            ]),
            lesson("Logarithmic inequalities", """
Monotonicity — base > 1: the sign stays; 0 < base < 1: the sign flips
""", """
## Examples
$$\\log_2 x > 3 \\Rightarrow x > 8$$
$$\\log_{0.5} x > 2 \\Rightarrow 0 < x < 0.25$$
Don't forget the condition $x > 0$.
""", [
                q("Solve log₃ x < 2.", "0 < x < 9", "x < 9", "x > 9"),
                q("Solve log₀.₅ x ≥ 1.", "0 < x ≤ 0.5", "x ≥ 0.5", "x ≤ 0.5"),
                q("Solve log₂ x ≥ 0.", "x ≥ 1", "x ≥ 0", "x > 2"),
            ]),
        ], [
            ("Solve log₂ (3x + 1) = 4.", "5", "3x + 1 = 16."),
            ("Solve log₃ (x + 2) + log₃ x = 1.", "1", "x(x + 2) = 3, x > 0."),
            ("How many integers satisfy log₂ x < 3?", "7", "0 < x < 8."),
        ]),

        topic("Antiderivative", "Antiderivatives and the indefinite integral", [
            lesson("What an antiderivative is", """
Antiderivative F — a function with F′(x) = f(x)
Integration constant C — any number; F(x) + C are all antiderivatives
""", """
## Idea
If $F'(x) = f(x)$, then $F$ is an antiderivative of $f$.
$x^3$ is an antiderivative of $3x^2$, and so is $x^3 + 5$.
$$\\int f(x)\\,dx = F(x) + C$$
""", [
                q("An antiderivative of 2x is…", "x²", "2", "x²/2"),
                q("An antiderivative of cos x is…", "sin x", "−sin x", "cos x"),
                q("Antiderivatives of one function differ by…", "a constant", "x", "nothing"),
            ]),
            lesson("Table of antiderivatives", """
Power rule — the antiderivative of xⁿ is xⁿ⁺¹/(n + 1), n ≠ −1
""", """
## Table
$$\\int x^n dx = \\frac{x^{n+1}}{n + 1} + C, \\quad \\int \\sin x\\,dx = -\\cos x + C, \\quad \\int \\cos x\\,dx = \\sin x + C$$
$$\\int e^x dx = e^x + C, \\qquad \\int \\frac{dx}{x} = \\ln|x| + C$$
Example: $\\int (6x^2 - 4x) dx = 2x^3 - 2x^2 + C$.
""", [
                q("∫ x⁴ dx = ?", "x⁵/5 + C", "4x³ + C", "x⁵ + C"),
                q("∫ sin x dx = ?", "−cos x + C", "cos x + C", "sin x + C"),
                q("∫ 5 dx = ?", "5x + C", "5 + C", "0"),
            ]),
        ], [
            ("F is an antiderivative of f(x) = 2x with F(0) = 3. Find F(2).", "7", "F(x) = x² + 3."),
            ("F is an antiderivative of f(x) = 3x² with F(1) = 0. Find F(2).", "7", "F(x) = x³ − 1."),
            ("F is an antiderivative of f(x) = 4x³ and F(1) = 5. Find F(0).", "4", "F(x) = x⁴ + C, C = 4."),
        ]),

        topic("Definite integral and area", "Newton–Leibniz formula and the area under a curve", [
            lesson("Newton–Leibniz formula", """
Definite integral — the number ∫ₐᵇ f(x) dx
Limits of integration — a (lower) and b (upper)
""", """
## Formula
$$\\int_a^b f(x)\\,dx = F(b) - F(a)$$
$$\\int_0^2 3x^2 dx = x^3 \\Big|_0^2 = 8 - 0 = 8$$
""", [
                q("∫₀¹ 2x dx = ?", "1", "2", "0"),
                q("∫₁³ 1 dx = ?", "2", "3", "1"),
                q("∫₀^π sin x dx = ?", "2", "0", "1"),
            ]),
            lesson("Area of a curved figure", """
Curved trapezoid — the figure under a graph y = f(x) ≥ 0 above [a; b]
""", """
## Area
$$S = \\int_a^b f(x)\\,dx$$
The area under $y = x^2$ on $[0; 3]$: $S = \\frac{x^3}{3}\\Big|_0^3 = 9$.
Between two graphs: $S = \\int_a^b (f(x) - g(x))\\,dx$ where $f \\ge g$.
""", [
                q("Area under y = 2 on [1; 4]?", "6", "8", "3"),
                q("Area under y = x on [0; 4]?", "8", "16", "4"),
                q("Area under y = x² on [0; 1]?", "1/3", "1", "1/2"),
            ]),
        ], [
            ("Calculate ∫₀³ x² dx.", "9", "x³/3 from 0 to 3.", "x^2"),
            ("Calculate ∫₁² (2x + 1) dx.", "4", "(x² + x) from 1 to 2: 6 − 2."),
            ("Find the area between y = x² and y = 4 (from x = −2 to 2). Write a/b.", "32/3",
             "∫ (4 − x²) dx from −2 to 2 = 16 − 16/3."),
        ]),

        topic("Prisms and pyramids", "Surface area and volume of prisms and pyramids", [
            lesson("Prisms", """
Prism — two equal parallel bases joined by parallelograms
Right prism — the side edges are perpendicular to the bases
Rectangular box — a prism with rectangles everywhere
""", """
## Formulas
$$V = S_{\\text{base}} \\cdot h, \\qquad S_{\\text{side}} = P_{\\text{base}} \\cdot h \\ (\\text{right prism})$$
Box $a \\times b \\times c$: $V = abc$, $S = 2(ab + bc + ac)$.
Cube with edge $a$: $V = a^3$, $S = 6a^2$.
""", [
                q("Volume of a box 2 × 3 × 5?", "30", "10", "62"),
                q("Surface area of a cube with edge 3?", "54", "27", "36"),
                q("A prism has base area 12 and height 5. V = ?", "60", "17", "30"),
            ]),
            lesson("Pyramids", """
Pyramid — a polygon base and triangles meeting at the apex
Regular pyramid — a regular polygon base, the apex above its center
""", """
## Volume
$$V = \\frac{1}{3} S_{\\text{base}} \\cdot h$$
A pyramid with a square base $6 \\times 6$ and height $5$: $V = \\frac{1}{3} \\cdot 36 \\cdot 5 = 60$.
A pyramid has $\\frac{1}{3}$ of the volume of a prism with the same base and height.
""", [
                q("A pyramid has base area 9 and height 4. V = ?", "12", "36", "13"),
                q("How many faces does a triangular pyramid have?", "4", "3", "5"),
                q("A prism and a pyramid have equal bases and heights. V_prism : V_pyramid = ?", "3", "2", "1"),
            ]),
        ], [
            ("Find the volume of a cube with edge 4.", "64", "a³."),
            ("Find the surface area of a box 2 × 3 × 4.", "52", "2(6 + 12 + 8)."),
            ("A regular pyramid has a square base with side 6 and height 4. Find its volume.", "48", "36 · 4 : 3."),
        ]),

        topic("Cylinder, cone and sphere", "Bodies of revolution: surface area and volume", [
            lesson("Cylinder and cone", """
Cylinder — two equal circles joined by a curved side
Cone — a circle base and a curved side to the apex
Slant height l — from the apex of a cone to the edge of the base
""", """
## Formulas (π stays as a letter)
$$V_{\\text{cyl}} = \\pi r^2 h, \\qquad S_{\\text{side cyl}} = 2\\pi r h$$
$$V_{\\text{cone}} = \\frac{1}{3}\\pi r^2 h, \\qquad S_{\\text{side cone}} = \\pi r l$$
""", [
                q("V of a cylinder with r = 2, h = 5?", "20π", "10π", "40π"),
                q("V of a cone with r = 3, h = 4?", "12π", "36π", "48π"),
                q("A cone with r = 3, h = 4 has slant height…", "5", "7", "√7"),
            ]),
            lesson("Sphere", """
Sphere — all points at distance R from the center
Ball — the sphere with the inside
""", """
## Formulas
$$S = 4\\pi R^2, \\qquad V = \\frac{4}{3}\\pi R^3$$
$R = 3$: $S = 36\\pi$, $V = 36\\pi$.
If $R$ doubles, $S$ grows 4 times and $V$ grows 8 times.
""", [
                q("Surface of a sphere with R = 2?", "16π", "8π", "32π/3"),
                q("R grew 3 times. V grew…", "27 times", "9 times", "3 times"),
                q("V of a ball with R = 3?", "36π", "27π", "12π"),
            ]),
        ], [
            ("A cylinder has r = 3 and h = 10. Its volume is kπ. Find k.", "90", "πr²h."),
            ("A cone has r = 6 and h = 8. Its volume is kπ. Find k.", "96", "πr²h/3."),
            ("A ball has volume 288π. Find its radius.", "6", "4/3 · R³ = 288."),
        ]),

        topic("Coordinates and vectors in space", "Points, distance, vectors and the dot product in 3D", [
            lesson("Coordinates in space", """
z-axis — the third axis, perpendicular to x and y
Point in space — (x; y; z)
""", """
## Distance and midpoint
$$AB = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2}$$
$$M = \\left(\\frac{x_1 + x_2}{2}; \\frac{y_1 + y_2}{2}; \\frac{z_1 + z_2}{2}\\right)$$
From $(0;0;0)$ to $(2;3;6)$: $\\sqrt{4 + 9 + 36} = 7$.
""", [
                q("Distance from (0; 0; 0) to (1; 2; 2)?", "3", "5", "9"),
                q("Midpoint of (2; 4; 6) and (4; 0; 2)?", "(3; 2; 4)", "(6; 4; 8)", "(1; −2; −2)"),
                q("Point (0; 0; 5) lies on…", "the z-axis", "the x-axis", "the xy-plane"),
            ]),
            lesson("Vectors in space", """
Vector in space — (x; y; z)
Dot product — a · b = x₁x₂ + y₁y₂ + z₁z₂
""", """
## Formulas
$$|\\vec a| = \\sqrt{x^2 + y^2 + z^2}, \\qquad \\vec a \\cdot \\vec b = x_1x_2 + y_1y_2 + z_1z_2$$
$(1; 2; 3) \\cdot (2; -1; 0) = 2 - 2 + 0 = 0$, so they are perpendicular.
""", [
                q("|(2; 3; 6)| = ?", "7", "11", "49"),
                q("(1; 0; 2) · (3; 5; 1) = ?", "5", "4", "10"),
                q("Vectors with dot product 0 are…", "perpendicular", "parallel", "equal"),
            ]),
        ], [
            ("Find the distance between (1; 2; 3) and (3; 5; 9).", "7", "√(4 + 9 + 36)."),
            ("Find the dot product of (2; −1; 3) and (4; 2; −1).", "3", "8 − 2 − 3."),
            ("Find k if (k; 2; −1) and (3; 1; 5) are perpendicular.", "1", "3k + 2 − 5 = 0."),
        ]),
    ],
}
