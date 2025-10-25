"""
Lesson content organized by subject and units
"""

LESSONS = {
    "algebra": {
        "name": "Algebra",
        "units": [
            {
                "id": "algebra1",
                "name": "Algebra 1: Linear Equations and Inequalities",
                "content": """
# Linear Equations and Inequalities

## What are Linear Equations?
A linear equation is an equation where the highest power of the variable is 1. The general form is: ax + b = c

## Key Concepts:
- **Solving for x**: Isolate the variable by performing inverse operations
- **Like Terms**: Combine terms with the same variable
- **Distributive Property**: a(b + c) = ab + ac

## Examples:
1. Solve: 2x + 5 = 13
   - Subtract 5 from both sides: 2x = 8
   - Divide by 2: x = 4

2. Solve: 3(x - 2) = 9
   - Distribute: 3x - 6 = 9
   - Add 6: 3x = 15
   - Divide by 3: x = 5

## Inequalities:
Inequalities use symbols like <, >, ≤, ≥ instead of =
- When multiplying or dividing by a negative number, flip the inequality sign!
"""
            },
            {
                "id": "algebra2",
                "name": "Algebra 2: Quadratic Equations and Functions",
                "content": """
# Quadratic Equations and Functions

## What are Quadratic Equations?
A quadratic equation has the form: ax² + bx + c = 0, where a ≠ 0

## Key Concepts:
- **Standard Form**: ax² + bx + c = 0
- **Factoring**: Express as (x + m)(x + n) = 0
- **Quadratic Formula**: x = (-b ± √(b² - 4ac)) / 2a

## Examples:
1. Solve by factoring: x² + 5x + 6 = 0
   - Factor: (x + 2)(x + 3) = 0
   - Solutions: x = -2 or x = -3

2. Solve using the quadratic formula: x² - 4x + 3 = 0
   - a = 1, b = -4, c = 3
   - x = (4 ± √(16 - 12)) / 2 = (4 ± 2) / 2
   - Solutions: x = 3 or x = 1

## Parabolas:
The graph of y = ax² + bx + c is a parabola
- Opens upward if a > 0, downward if a < 0
- Vertex formula: x = -b / 2a
"""
            }
        ]
    },
    "trigonometry": {
        "name": "Trigonometry",
        "units": [
            {
                "id": "trig-basics",
                "name": "Trigonometric Ratios and Right Triangles",
                "content": """
# Trigonometric Ratios and Right Triangles

## The Basic Trigonometric Ratios:
In a right triangle with angle θ:
- **sin(θ)** = opposite / hypotenuse
- **cos(θ)** = adjacent / hypotenuse
- **tan(θ)** = opposite / adjacent

## Mnemonic: SOH-CAH-TOA
- Sine = Opposite / Hypotenuse
- Cosine = Adjacent / Hypotenuse
- Tangent = Opposite / Adjacent

## Special Angles:
- sin(30°) = 1/2, cos(30°) = √3/2, tan(30°) = 1/√3
- sin(45°) = √2/2, cos(45°) = √2/2, tan(45°) = 1
- sin(60°) = √3/2, cos(60°) = 1/2, tan(60°) = √3

## Pythagorean Theorem:
In a right triangle: a² + b² = c² (where c is the hypotenuse)
"""
            },
            {
                "id": "trig-identities",
                "name": "Trigonometric Identities",
                "content": """
# Trigonometric Identities

## Fundamental Identities:
1. **Pythagorean Identity**: sin²(θ) + cos²(θ) = 1
2. **Tangent Identity**: tan(θ) = sin(θ) / cos(θ)
3. **Reciprocal Identities**:
   - csc(θ) = 1 / sin(θ)
   - sec(θ) = 1 / cos(θ)
   - cot(θ) = 1 / tan(θ)

## Double Angle Formulas:
- sin(2θ) = 2sin(θ)cos(θ)
- cos(2θ) = cos²(θ) - sin²(θ)
- tan(2θ) = 2tan(θ) / (1 - tan²(θ))

## Examples:
1. Simplify: sin²(x) + cos²(x)
   - Using Pythagorean identity: = 1

2. If sin(θ) = 3/5, find cos(θ)
   - sin²(θ) + cos²(θ) = 1
   - (3/5)² + cos²(θ) = 1
   - cos²(θ) = 16/25
   - cos(θ) = 4/5
"""
            },
            {
                "id": "trig-graphs",
                "name": "Graphs of Trigonometric Functions",
                "content": """
# Graphs of Trigonometric Functions

## Sine and Cosine Graphs:
**y = sin(x)**:
- Period: 2π
- Amplitude: 1
- Range: [-1, 1]
- Starts at origin (0,0)

**y = cos(x)**:
- Period: 2π
- Amplitude: 1
- Range: [-1, 1]
- Starts at maximum (0,1)

## Transformations:
For y = A·sin(B(x - C)) + D:
- **A**: Amplitude (vertical stretch)
- **B**: Affects period (Period = 2π/B)
- **C**: Horizontal shift (phase shift)
- **D**: Vertical shift

## Examples:
1. y = 2sin(x): Amplitude doubled to 2
2. y = sin(2x): Period halved to π
3. y = sin(x - π/2): Shifted right by π/2
"""
            }
        ]
    },
    "calculus": {
        "name": "Calculus",
        "units": [
            {
                "id": "calc-limits",
                "name": "Limits and Continuity",
                "content": """
# Limits and Continuity

## What is a Limit?
The limit of f(x) as x approaches a is the value that f(x) gets closer to as x gets closer to a.

Notation: lim(x→a) f(x) = L

## Finding Limits:
1. **Direct Substitution**: Simply plug in the value
2. **Factoring**: Factor and cancel common terms
3. **Rationalization**: Multiply by conjugate

## Examples:
1. lim(x→2) (x² + 3x)
   - Direct substitution: 2² + 3(2) = 10

2. lim(x→3) (x² - 9)/(x - 3)
   - Factor: (x + 3)(x - 3)/(x - 3)
   - Cancel: x + 3
   - Substitute: 3 + 3 = 6

## Continuity:
A function is continuous at x = a if:
1. f(a) is defined
2. lim(x→a) f(x) exists
3. lim(x→a) f(x) = f(a)
"""
            },
            {
                "id": "calc-derivatives",
                "name": "Derivatives and Differentiation",
                "content": """
# Derivatives and Differentiation

## What is a Derivative?
The derivative measures the rate of change of a function. It represents the slope of the tangent line.

Notation: f'(x), dy/dx, df/dx

## Power Rule:
If f(x) = xⁿ, then f'(x) = n·xⁿ⁻¹

## Basic Derivative Rules:
1. **Constant**: d/dx(c) = 0
2. **Power Rule**: d/dx(xⁿ) = nxⁿ⁻¹
3. **Sum Rule**: d/dx(f + g) = f' + g'
4. **Product Rule**: d/dx(fg) = f'g + fg'
5. **Quotient Rule**: d/dx(f/g) = (f'g - fg')/g²

## Examples:
1. Find f'(x) if f(x) = x³
   - Using power rule: f'(x) = 3x²

2. Find f'(x) if f(x) = 4x² + 2x - 1
   - f'(x) = 8x + 2

3. Find the slope at x = 2 for f(x) = x²
   - f'(x) = 2x
   - f'(2) = 4
"""
            },
            {
                "id": "calc-applications",
                "name": "Applications of Derivatives",
                "content": """
# Applications of Derivatives

## Finding Maximum and Minimum Values:
1. Find f'(x)
2. Set f'(x) = 0 and solve for critical points
3. Use second derivative test or first derivative test

## Optimization Problems:
Use derivatives to find maximum or minimum values in real-world scenarios.

## Examples:
1. Find critical points of f(x) = x³ - 3x + 2
   - f'(x) = 3x² - 3
   - Set equal to 0: 3x² - 3 = 0
   - x² = 1
   - x = ±1

## Related Rates:
Problems where multiple quantities change with respect to time.

## Motion Problems:
- Position: s(t)
- Velocity: v(t) = s'(t)
- Acceleration: a(t) = v'(t) = s''(t)
"""
            }
        ]
    }
}

