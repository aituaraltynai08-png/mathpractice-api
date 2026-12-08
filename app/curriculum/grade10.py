from app.curriculum import lesson, q, topic

GRADE = {
    "about": "Functions and their properties, trigonometric functions and equations, the derivative and "
             "its uses, probability, and lines and planes in space.",
    "topics": [
        topic("Functions and their properties", "Domain, range, monotonicity, even and odd functions", [
            lesson("Domain and range", """
Domain — all x for which the function is defined
Range — all values y the function takes
""", """
## Typical limits
- a fraction: the denominator $\\ne 0$
- an even root: the expression under it $\\ge 0$
$$y = \\frac{1}{x - 3}: \\ x \\ne 3, \\qquad y = \\sqrt{x + 2}: \\ x \\ge -2$$
The range of $y = x^2$ is $[0; +\\infty)$.
""", [
                q("The domain of y = √(x − 5) is…", "x ≥ 5", "x > 5", "x ≥ 0"),
                q("The domain of y = 2/(x + 1) is…", "x ≠ −1", "x ≠ 1", "x > −1"),
                q("The range of y = x² + 3 is…", "[3; +∞)", "all numbers", "[0; +∞)"),
            ]),
            lesson("Monotonicity and parity", """
Increasing function — bigger x gives bigger y
Even function — f(−x) = f(x), symmetric about the y-axis
Odd function — f(−x) = −f(x), symmetric about the origin
""", """
## Examples
- $y = x^2$ and $y = \\cos x$ are **even**
- $y = x^3$ and $y = \\sin x$ are **odd**
- $y = x + 1$ is neither
$y = 2x - 1$ increases everywhere, $y = -3x$ decreases.
""", [
                q("y = x⁴ is…", "even", "odd", "neither"),
                q("y = x³ − x is…", "odd", "even", "neither"),
                q("y = 5 − 2x is…", "decreasing", "increasing", "constant"),
            ]),
        ], [
            ("How many integers are NOT in the domain of y = 1/((x − 1)(x + 4))?", "2", "x ≠ 1 and x ≠ −4."),
            ("Find the smallest x in the domain of y = √(2x − 8).", "4", "2x − 8 ≥ 0."),
            ("f is odd and f(3) = 7. Find f(−3).", "-7", "f(−x) = −f(x)."),
        ]),

        topic("Trigonometric functions", "Graphs of sin x, cos x, tan x, period and range", [
            lesson("Sine and cosine graphs", """
Period — the smallest T > 0 with f(x + T) = f(x)
Amplitude — the largest deviation from the middle line
""", """
## y = sin x and y = cos x
- range $[-1; 1]$, period $2\\pi$
- $y = A\\sin(kx)$ has range $[-|A|; |A|]$ and period $\\frac{2\\pi}{|k|}$
$y = 3\\sin 2x$: range $[-3; 3]$, period $\\pi$.
""", [
                q("The period of y = sin x is…", "2π", "π", "π/2"),
                q("The range of y = 2cos x is…", "[−2; 2]", "[−1; 1]", "[0; 2]"),
                q("The period of y = cos 4x is…", "π/2", "4π", "2π"),
            ]),
            lesson("Tangent", """
Tangent — tan x = sin x / cos x
""", """
## y = tan x
- defined where $\\cos x \\ne 0$: $x \\ne \\frac{\\pi}{2} + \\pi n$
- range: all real numbers, period $\\pi$
- $\\tan 0 = 0$, $\\tan \\frac{\\pi}{4} = 1$
""", [
                q("The period of y = tan x is…", "π", "2π", "π/2"),
                q("tan(π/4) = ?", "1", "0", "√3"),
                q("tan x is not defined at x = …", "π/2", "π", "0"),
            ]),
        ], [
            ("Find the largest value of y = 4 sin x − 1.", "3", "sin x ≤ 1."),
            ("Find the period of y = sin(x/2) as a multiple of π (write the number k in kπ).", "4", "2π : (1/2)."),
            ("Find the smallest value of y = 3 − 2cos x.", "1", "cos x ≤ 1."),
        ]),

        topic("Trigonometric equations", "sin x = a, cos x = a, tan x = a and simple equations", [
            lesson("Simplest equations", """
arcsin a — the angle in [−π/2; π/2] whose sine is a
arccos a — the angle in [0; π] whose cosine is a
""", """
## General solutions
$$\\sin x = a: \\ x = (-1)^n \\arcsin a + \\pi n$$
$$\\cos x = a: \\ x = \\pm \\arccos a + 2\\pi n$$
$$\\tan x = a: \\ x = \\arctan a + \\pi n$$
Special cases: $\\sin x = 0 \\Rightarrow x = \\pi n$, $\\cos x = 0 \\Rightarrow x = \\frac{\\pi}{2} + \\pi n$.
""", [
                q("arcsin(1/2) = ?", "π/6", "π/3", "π/4"),
                q("Does cos x = 2 have solutions?", "No", "Yes", "One"),
                q("arccos(0) = ?", "π/2", "0", "π"),
            ]),
            lesson("Reducing to a quadratic", """
Substitution — replace sin x or cos x with t
""", """
## Example
$$2\\sin^2 x - \\sin x - 1 = 0, \\quad t = \\sin x$$
$$2t^2 - t - 1 = 0 \\Rightarrow t = 1 \\text{ or } t = -\\frac{1}{2}$$
Remember: $|t| \\le 1$ for sine and cosine.
""", [
                q("In cos²x − cos x = 0 the substitution t = cos x gives…", "t² − t = 0", "t − 1 = 0", "t² = 1"),
                q("t = sin x and t = 3. Then…", "no solutions", "x = 3", "x = π/3"),
                q("Solutions of sin x = 1 on [0; 2π]?", "π/2", "π", "0 and π"),
            ]),
        ], [
            ("How many solutions does sin x = 0 have on [0; 2π]?", "3", "0, π, 2π."),
            ("Solve cos x = 1/2 on [0°; 180°]. Give the answer in degrees.", "60", "arccos(1/2)."),
            ("How many solutions does 2sin²x − sin x = 0 have on [0; π]?", "4", "sin x = 0 or sin x = 1/2: 0, π/6, 5π/6, π."),
        ]),

        topic("The derivative", "Rate of change, the definition and the table of derivatives", [
            lesson("What a derivative is", """
Derivative — the instantaneous rate of change of a function
Tangent slope — f′(x₀) is the slope of the tangent at x₀
""", """
## Meaning
If $s(t)$ is the position, then $s'(t)$ is the speed.
$$f'(x) = \\lim_{\\Delta x \\to 0} \\frac{f(x + \\Delta x) - f(x)}{\\Delta x}$$
""", [
                q("If s(t) is the path, s′(t) is…", "the speed", "the time", "the path"),
                q("f′(x₀) equals the slope of…", "the tangent at x₀", "the x-axis", "the y-axis"),
                q("The derivative of a constant is…", "0", "1", "the constant"),
            ]),
            lesson("Table of derivatives", """
Power rule — (xⁿ)′ = n · xⁿ⁻¹
""", """
## Table
$$(C)' = 0, \\quad (x^n)' = nx^{n-1}, \\quad (\\sin x)' = \\cos x, \\quad (\\cos x)' = -\\sin x$$
$$(\\sqrt{x})' = \\frac{1}{2\\sqrt{x}}$$
Example: $(x^5)' = 5x^4$.
""", [
                q("(x³)′ = ?", "3x²", "x²", "3x³"),
                q("(sin x)′ = ?", "cos x", "−cos x", "−sin x"),
                q("(7x)′ = ?", "7", "7x", "0"),
            ]),
        ], [
            ("f(x) = x⁴. Find f′(2).", "32", "4x³ at x = 2."),
            ("f(x) = √x. Find f′(4).", "0.25", "1/(2√4)."),
            ("A body moves by s(t) = t² (m). Find its speed at t = 5 s (m/s).", "10", "s′(t) = 2t."),
        ]),

        topic("Rules of differentiation", "Sum, product, quotient and chain rules", [
            lesson("Sum and product", """
Sum rule — (u + v)′ = u′ + v′
Product rule — (uv)′ = u′v + uv′
""", """
## Examples
$$(x^3 + 5x - 2)' = 3x^2 + 5$$
$$(x\\sin x)' = \\sin x + x\\cos x$$
$$(4x^2)' = 8x$$
""", [
                q("(x² + 3x)′ = ?", "2x + 3", "2x + 3x", "x + 3"),
                q("(5x⁴)′ = ?", "20x³", "5x³", "20x⁴"),
                q("(x · cos x)′ = ?", "cos x − x sin x", "−sin x", "cos x + x sin x"),
            ]),
            lesson("Quotient and chain", """
Quotient rule — (u/v)′ = (u′v − uv′)/v²
Chain rule — (f(g(x)))′ = f′(g(x)) · g′(x)
""", """
## Examples
$$\\left(\\frac{x}{x + 1}\\right)' = \\frac{(x + 1) - x}{(x + 1)^2} = \\frac{1}{(x + 1)^2}$$
$$((2x + 1)^3)' = 3(2x + 1)^2 \\cdot 2$$
$$(\\sin 3x)' = 3\\cos 3x$$
""", [
                q("((3x − 1)²)′ = ?", "6(3x − 1)", "2(3x − 1)", "3(3x − 1)²"),
                q("(cos 2x)′ = ?", "−2 sin 2x", "2 sin 2x", "−sin 2x"),
                q("(1/x)′ = ?", "−1/x²", "1/x²", "ln x"),
            ]),
        ], [
            ("f(x) = x³ − 4x + 1. Find f′(2).", "8", "3x² − 4."),
            ("f(x) = (2x − 3)⁴. Find f′(2).", "8", "4(2x − 3)³ · 2."),
            ("f(x) = x²·(x − 1). Find f′(3).", "21", "f = x³ − x², f′ = 3x² − 2x."),
        ]),

        topic("Using the derivative", "Increasing and decreasing, extrema and the largest and smallest values", [
            lesson("Monotonicity and extrema", """
Critical point — f′(x) = 0 or does not exist
Maximum / minimum — where f′ changes sign from + to − / from − to +
""", """
## Steps
1. Find $f'(x)$. 2. Solve $f'(x) = 0$. 3. Check the signs.
$f(x) = x^3 - 3x$: $f'(x) = 3x^2 - 3 = 0$, $x = \\pm 1$.
Signs $+, -, +$: max at $x = -1$, min at $x = 1$.
""", [
                q("If f′(x) > 0 on an interval, f…", "increases", "decreases", "is constant"),
                q("Critical points of f(x) = x² − 6x?", "x = 3", "x = 6", "x = 0 and 6"),
                q("f′ changes from − to + at x₀. x₀ is…", "a minimum", "a maximum", "not an extremum"),
            ]),
            lesson("Largest and smallest values", """
Largest value on [a; b] — compare f at critical points inside and at the ends
""", """
## Example: f(x) = x² − 4x on [0; 5]
- $f'(x) = 2x - 4 = 0$, $x = 2$
- $f(0) = 0$, $f(2) = -4$, $f(5) = 5$
Smallest: $-4$, largest: $5$.
""", [
                q("Smallest value of x² on [−1; 3]?", "0", "1", "9"),
                q("Largest value of x² on [−1; 3]?", "9", "1", "3"),
                q("Where to check values on [a; b]?", "critical points and ends", "only ends", "only x = 0"),
            ]),
        ], [
            ("Find the minimum point of f(x) = x² − 8x + 3.", "4", "f′(x) = 2x − 8.", "x^2 - 8*x + 3"),
            ("Find the maximum point of f(x) = −x³ + 3x.", "1", "f′ = −3x² + 3; check the signs.", "-x^3 + 3*x"),
            ("Find the largest value of f(x) = x³ − 3x on [0; 2].", "2", "f(0) = 0, f(1) = −2, f(2) = 2."),
        ]),

        topic("Tangent line", "The equation of a tangent to a graph", [
            lesson("The tangent equation", """
Tangent line — touches the graph at one point and has slope f′(x₀)
""", """
## Formula
$$y = f(x_0) + f'(x_0)(x - x_0)$$
$f(x) = x^2$ at $x_0 = 1$: $f(1) = 1$, $f'(1) = 2$, so $y = 1 + 2(x - 1) = 2x - 1$.
""", [
                q("The slope of the tangent to y = x³ at x = 1 is…", "3", "1", "0"),
                q("The tangent to y = x² at x = 0 is…", "y = 0", "y = x", "x = 0"),
                q("The slope of the tangent to y = 5x + 2 is…", "5", "2", "7"),
            ]),
            lesson("Tangent with a given slope", """
Parallel tangent — has the same slope as the given line
""", """
## Example
Find where the tangent to $y = x^2 - 3x$ is parallel to $y = x$.
$f'(x) = 2x - 3 = 1 \\Rightarrow x_0 = 2$.
A horizontal tangent means $f'(x_0) = 0$.
""", [
                q("Where is the tangent to y = x² horizontal?", "x = 0", "x = 1", "nowhere"),
                q("Tangent to y = x² parallel to y = 4x + 1 touches at x = …", "2", "4", "1"),
                q("Tangent to y = sin x at x = 0 has slope…", "1", "0", "−1"),
            ]),
        ], [
            ("Find the slope of the tangent to y = x³ − 2x at x = 2.", "10", "3x² − 2."),
            ("The tangent to y = x² at x₀ = 3 is y = kx + b. Find b.", "-9", "y = 9 + 6(x − 3)."),
            ("At which x is the tangent to y = x² − 6x + 1 horizontal?", "3", "f′(x) = 0."),
        ]),

        topic("Probability and statistics", "Sum and product of probabilities, independent events, dispersion", [
            lesson("Operations with events", """
Incompatible events — can't happen together
Independent events — one doesn't change the probability of the other
""", """
## Rules
- incompatible: $P(A \\text{ or } B) = P(A) + P(B)$
- independent: $P(A \\text{ and } B) = P(A) \\cdot P(B)$
Two shots with $p = 0.8$ each: $P(\\text{both hit}) = 0.64$.
""", [
                q("P(A) = 0.5, P(B) = 0.4, independent. P(A and B) = ?", "0.2", "0.9", "0.1"),
                q("A die: P(1 or 6) = ?", "1/3", "1/6", "1/36"),
                q("A coin tossed 3 times. P(three heads) = ?", "1/8", "1/3", "1/6"),
            ]),
            lesson("Variance and standard deviation", """
Variance — the mean of the squared deviations from the mean
Standard deviation — the square root of the variance
""", """
## Example: 2, 4, 6
Mean $4$. Deviations $-2, 0, 2$. Squares $4, 0, 4$.
$$D = \\frac{4 + 0 + 4}{3} = \\frac{8}{3}, \\qquad \\sigma = \\sqrt{D}$$
Bigger variance means the data is more spread out.
""", [
                q("Variance of 5, 5, 5?", "0", "5", "15"),
                q("σ is the square root of…", "the variance", "the mean", "the range"),
                q("Which set is more spread out?", "1, 10, 20", "9, 10, 11", "10, 10, 10"),
            ]),
        ], [
            ("Two independent shooters hit with probability 0.7 and 0.9. Find P(both hit).", "0.63", "0.7 · 0.9."),
            ("A shooter hits with probability 0.6. Find P(miss twice in a row).", "0.16", "0.4 · 0.4."),
            ("Find the variance of 1, 3, 5, 7.", "5", "Mean 4, squares 9, 1, 1, 9."),
        ]),

        topic("Lines and planes in space", "Axioms of stereometry and parallel lines and planes", [
            lesson("Axioms of stereometry", """
Stereometry — geometry of space
Plane — a flat surface that goes on forever
Skew lines — do not cross and are not parallel
""", """
## Axioms and facts
- Through three points not on one line there is exactly one plane.
- If two points of a line are in a plane, the whole line is in it.
- Two planes that share a point cross along a line.
Two lines in space can cross, be parallel or be **skew**.
""", [
                q("How many planes pass through 3 points not on one line?", "one", "two", "infinitely many"),
                q("Lines that don't cross and aren't parallel are…", "skew", "perpendicular", "equal"),
                q("Two different planes with a common point cross along…", "a line", "a point", "a plane"),
            ]),
            lesson("Parallel lines and planes", """
Line parallel to a plane — they have no common points
Parallel planes — have no common points
""", """
## Tests
- A line is parallel to a plane if it is parallel to some line in that plane.
- Two planes are parallel if two crossing lines of one are parallel to the other plane.
In a cube $ABCDA_1B_1C_1D_1$ the faces $ABCD$ and $A_1B_1C_1D_1$ are parallel.
""", [
                q("How many edges of a cube are parallel to one given edge?", "3", "4", "2"),
                q("Opposite faces of a cube are…", "parallel", "perpendicular", "crossing"),
                q("How many edges does a cube have?", "12", "8", "6"),
            ]),
        ], [
            ("How many faces does a cube have?", "6", "Count top, bottom and sides."),
            ("How many pairs of parallel faces does a rectangular box have?", "3", "Each face has one parallel."),
            ("How many edges of a cube are skew to one given edge?", "4", "12 − 1 − 3 parallel − 4 crossing."),
        ]),

        topic("Perpendicularity in space", "Perpendicular line and plane, theorem of three perpendiculars", [
            lesson("Line perpendicular to a plane", """
Perpendicular to a plane — perpendicular to every line in the plane
Projection — the 'shadow' of a segment on a plane
""", """
## Test
A line is perpendicular to a plane if it is perpendicular to **two crossing** lines of that plane.
The distance from a point to a plane is the length of the perpendicular.
""", [
                q("To prove a line ⟂ plane, it must be ⟂ to…", "two crossing lines in it", "one line in it",
                  "all lines outside"),
                q("The shortest segment from a point to a plane is…", "the perpendicular", "any oblique", "the projection"),
                q("In a cube, edge AA₁ is perpendicular to face…", "ABCD", "AA₁B₁B", "BB₁C₁C"),
            ]),
            lesson("Theorem of three perpendiculars", """
Oblique line — a segment from a point to a plane that is not perpendicular
""", """
## Theorem
A line in a plane is perpendicular to an oblique line if and only if it is perpendicular to its projection.
## Oblique and projection
$$\\text{oblique}^2 = \\text{perpendicular}^2 + \\text{projection}^2$$
Perpendicular $4$, projection $3$: the oblique line is $5$.
""", [
                q("Perpendicular 6, projection 8. The oblique line is…", "10", "14", "2"),
                q("The oblique line is 13, the perpendicular is 5. The projection is…", "12", "8", "18"),
                q("The longer oblique line has…", "the longer projection", "the shorter projection",
                  "the same projection"),
            ]),
        ], [
            ("From a point 12 cm above a plane an oblique line of 13 cm is drawn. Find its projection in cm.", "5",
             "13² − 12²."),
            ("Find the diagonal of a cube with edge 2√3 (the answer is a whole number).", "6", "d = a√3."),
            ("A box is 3 × 4 × 12. Find its diagonal.", "13", "√(9 + 16 + 144)."),
        ]),
    ],
}
