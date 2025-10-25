"""
Practice problems organized by subject and units
Each problem has: question, choices, correct_answer, explanation
"""

PROBLEMS = {
    "algebra": {
        "algebra1": [
            {
                "id": "alg1_q1",
                "question": "Solve for x: 3x + 7 = 22",
                "choices": ["x = 3", "x = 5", "x = 7", "x = 15"],
                "correct_answer": 1,
                "explanation": "To solve 3x + 7 = 22, subtract 7 from both sides to get 3x = 15, then divide both sides by 3 to get x = 5."
            },
            {
                "id": "alg1_q2",
                "question": "Solve for x: 2(x - 4) = 10",
                "choices": ["x = 5", "x = 7", "x = 9", "x = 11"],
                "correct_answer": 2,
                "explanation": "First, distribute: 2x - 8 = 10. Then add 8 to both sides: 2x = 18. Finally, divide by 2: x = 9."
            },
            {
                "id": "alg1_q3",
                "question": "Which inequality represents 'x is at least 5'?",
                "choices": ["x < 5", "x > 5", "x ≤ 5", "x ≥ 5"],
                "correct_answer": 3,
                "explanation": "'At least 5' means x can be 5 or greater, which is written as x ≥ 5."
            },
            {
                "id": "alg1_q4",
                "question": "Solve for x: 5x - 12 = 3x + 8",
                "choices": ["x = 4", "x = 8", "x = 10", "x = 20"],
                "correct_answer": 2,
                "explanation": "Subtract 3x from both sides: 2x - 12 = 8. Add 12 to both sides: 2x = 20. Divide by 2: x = 10."
            },
            {
                "id": "alg1_q5",
                "question": "Solve for x: -3x + 15 = 6",
                "choices": ["x = -3", "x = 3", "x = 7", "x = 21"],
                "correct_answer": 1,
                "explanation": "Subtract 15 from both sides: -3x = -9. Divide by -3: x = 3."
            },
            {
                "id": "alg1_q6",
                "question": "Solve for x: (x + 5)/3 = 4",
                "choices": ["x = 2", "x = 7", "x = 12", "x = 17"],
                "correct_answer": 1,
                "explanation": "Multiply both sides by 3: x + 5 = 12. Subtract 5 from both sides: x = 7."
            },
            {
                "id": "alg1_q7",
                "question": "Which inequality is the solution to -2x < 10?",
                "choices": ["x < -5", "x > -5", "x < 5", "x > 5"],
                "correct_answer": 1,
                "explanation": "Divide both sides by -2, and remember to flip the inequality sign when dividing by a negative: x > -5."
            },
            {
                "id": "alg1_q8",
                "question": "Solve for x: 4(x + 2) - 3 = 21",
                "choices": ["x = 3", "x = 4", "x = 5", "x = 6"],
                "correct_answer": 1,
                "explanation": "Distribute: 4x + 8 - 3 = 21, which simplifies to 4x + 5 = 21. Subtract 5: 4x = 16. Divide by 4: x = 4."
            }
        ],
        "algebra2": [
            {
                "id": "alg2_q1",
                "question": "Factor: x² + 7x + 12",
                "choices": ["(x + 3)(x + 4)", "(x + 2)(x + 6)", "(x + 1)(x + 12)", "(x + 3)(x + 5)"],
                "correct_answer": 0,
                "explanation": "We need two numbers that multiply to 12 and add to 7. Those numbers are 3 and 4, so x² + 7x + 12 = (x + 3)(x + 4)."
            },
            {
                "id": "alg2_q2",
                "question": "What are the solutions to x² - 5x + 6 = 0?",
                "choices": ["x = 1, x = 6", "x = 2, x = 3", "x = -2, x = -3", "x = 1, x = -6"],
                "correct_answer": 1,
                "explanation": "Factor: (x - 2)(x - 3) = 0. Setting each factor to zero gives x = 2 or x = 3."
            },
            {
                "id": "alg2_q3",
                "question": "For the parabola y = x² - 4x + 3, what is the x-coordinate of the vertex?",
                "choices": ["x = -2", "x = 1", "x = 2", "x = 4"],
                "correct_answer": 2,
                "explanation": "Using the vertex formula x = -b/(2a), where a = 1 and b = -4: x = -(-4)/(2·1) = 4/2 = 2."
            },
            {
                "id": "alg2_q4",
                "question": "Factor: x² - 9",
                "choices": ["(x - 3)(x - 3)", "(x + 3)(x + 3)", "(x - 3)(x + 3)", "(x - 9)(x + 1)"],
                "correct_answer": 2,
                "explanation": "This is a difference of squares: a² - b² = (a - b)(a + b). So x² - 9 = (x - 3)(x + 3)."
            },
            {
                "id": "alg2_q5",
                "question": "What are the solutions to x² + 2x - 8 = 0?",
                "choices": ["x = -4, x = 2", "x = 4, x = -2", "x = -1, x = 8", "x = 1, x = -8"],
                "correct_answer": 0,
                "explanation": "Factor: (x + 4)(x - 2) = 0. Setting each factor to zero gives x = -4 or x = 2."
            },
            {
                "id": "alg2_q6",
                "question": "Using the quadratic formula, find x for x² - 6x + 8 = 0",
                "choices": ["x = 2, x = 4", "x = -2, x = -4", "x = 1, x = 8", "x = 3, x = 3"],
                "correct_answer": 0,
                "explanation": "Using x = (-b ± √(b²-4ac))/(2a): x = (6 ± √(36-32))/2 = (6 ± 2)/2, giving x = 4 or x = 2."
            },
            {
                "id": "alg2_q7",
                "question": "For y = -2x² + 8x - 3, does the parabola open upward or downward?",
                "choices": ["Upward", "Downward", "Neither", "Cannot determine"],
                "correct_answer": 1,
                "explanation": "The parabola opens downward because the coefficient of x² is negative (a = -2 < 0)."
            },
            {
                "id": "alg2_q8",
                "question": "Factor: x² + 10x + 25",
                "choices": ["(x + 5)(x + 5)", "(x + 10)(x + 2.5)", "(x - 5)(x - 5)", "(x + 25)(x + 1)"],
                "correct_answer": 0,
                "explanation": "This is a perfect square trinomial: x² + 10x + 25 = (x + 5)²."
            }
        ]
    },
    "trigonometry": {
        "trig-basics": [
            {
                "id": "trig1_q1",
                "question": "In a right triangle, if the opposite side is 3 and the hypotenuse is 5, what is sin(θ)?",
                "choices": ["3/5", "4/5", "3/4", "5/3"],
                "correct_answer": 0,
                "explanation": "sin(θ) = opposite/hypotenuse = 3/5."
            },
            {
                "id": "trig1_q2",
                "question": "What is the value of tan(45°)?",
                "choices": ["0", "1/2", "1", "√2"],
                "correct_answer": 2,
                "explanation": "At 45°, the opposite and adjacent sides are equal in a right triangle, so tan(45°) = opposite/adjacent = 1."
            },
            {
                "id": "trig1_q3",
                "question": "If cos(θ) = 0.6 and sin(θ) = 0.8, what is tan(θ)?",
                "choices": ["0.75", "1.33", "1.5", "2"],
                "correct_answer": 1,
                "explanation": "tan(θ) = sin(θ)/cos(θ) = 0.8/0.6 = 1.33 (approximately 4/3)."
            },
            {
                "id": "trig1_q4",
                "question": "What is the value of sin(30°)?",
                "choices": ["1/2", "√2/2", "√3/2", "1"],
                "correct_answer": 0,
                "explanation": "sin(30°) = 1/2. This is one of the special angle values you should memorize."
            },
            {
                "id": "trig1_q5",
                "question": "In a right triangle with hypotenuse 10 and adjacent side 6, what is cos(θ)?",
                "choices": ["0.6", "0.8", "6/10", "Both A and C"],
                "correct_answer": 3,
                "explanation": "cos(θ) = adjacent/hypotenuse = 6/10 = 0.6. Both answers are equivalent."
            },
            {
                "id": "trig1_q6",
                "question": "If sin(θ) = 5/13, and θ is in a right triangle, what is the hypotenuse?",
                "choices": ["5", "13", "12", "Cannot determine"],
                "correct_answer": 1,
                "explanation": "In sin(θ) = opposite/hypotenuse = 5/13, the hypotenuse is 13."
            },
            {
                "id": "trig1_q7",
                "question": "What is cos(60°)?",
                "choices": ["1/2", "√2/2", "√3/2", "1"],
                "correct_answer": 0,
                "explanation": "cos(60°) = 1/2. This is a special angle value."
            },
            {
                "id": "trig1_q8",
                "question": "If tan(θ) = 3/4, what is the ratio of opposite to adjacent?",
                "choices": ["4/3", "3/4", "3/5", "4/5"],
                "correct_answer": 1,
                "explanation": "tan(θ) = opposite/adjacent, so if tan(θ) = 3/4, then opposite/adjacent = 3/4."
            }
        ],
        "trig-identities": [
            {
                "id": "trig2_q1",
                "question": "Simplify: sin²(x) + cos²(x)",
                "choices": ["0", "1", "2", "sin(2x)"],
                "correct_answer": 1,
                "explanation": "This is the fundamental Pythagorean identity: sin²(x) + cos²(x) = 1."
            },
            {
                "id": "trig2_q2",
                "question": "If sin(θ) = 3/5, what is cos²(θ)?",
                "choices": ["9/25", "16/25", "4/5", "3/4"],
                "correct_answer": 1,
                "explanation": "Using sin²(θ) + cos²(θ) = 1: (3/5)² + cos²(θ) = 1, so cos²(θ) = 1 - 9/25 = 16/25."
            },
            {
                "id": "trig2_q3",
                "question": "What is tan(θ) in terms of sin(θ) and cos(θ)?",
                "choices": ["sin(θ) · cos(θ)", "sin(θ) / cos(θ)", "cos(θ) / sin(θ)", "sin(θ) + cos(θ)"],
                "correct_answer": 1,
                "explanation": "The tangent identity states that tan(θ) = sin(θ) / cos(θ)."
            },
            {
                "id": "trig2_q4",
                "question": "What is the reciprocal identity for sin(θ)?",
                "choices": ["cos(θ)", "csc(θ)", "sec(θ)", "cot(θ)"],
                "correct_answer": 1,
                "explanation": "The reciprocal of sin(θ) is csc(θ) (cosecant). csc(θ) = 1/sin(θ)."
            },
            {
                "id": "trig2_q5",
                "question": "Simplify: 1 - sin²(x)",
                "choices": ["cos(x)", "cos²(x)", "1", "sin(x)"],
                "correct_answer": 1,
                "explanation": "From sin²(x) + cos²(x) = 1, we can rearrange to get cos²(x) = 1 - sin²(x)."
            },
            {
                "id": "trig2_q6",
                "question": "If cos(θ) = 4/5 and θ is acute, what is sin(θ)?",
                "choices": ["3/5", "4/5", "5/4", "1"],
                "correct_answer": 0,
                "explanation": "Using sin²(θ) + cos²(θ) = 1: sin²(θ) + 16/25 = 1, so sin²(θ) = 9/25, therefore sin(θ) = 3/5."
            },
            {
                "id": "trig2_q7",
                "question": "What is sec(θ) equal to?",
                "choices": ["1/sin(θ)", "1/cos(θ)", "1/tan(θ)", "sin(θ)/cos(θ)"],
                "correct_answer": 1,
                "explanation": "sec(θ) is the reciprocal of cos(θ), so sec(θ) = 1/cos(θ)."
            },
            {
                "id": "trig2_q8",
                "question": "If tan(θ) = 1, what is sin(θ)cos(θ)?",
                "choices": ["1/2", "1", "√2/2", "1/√2"],
                "correct_answer": 0,
                "explanation": "If tan(θ) = 1, then θ = 45°. sin(45°) = cos(45°) = √2/2, so sin(45°)cos(45°) = (√2/2)(√2/2) = 2/4 = 1/2."
            }
        ],
        "trig-graphs": [
            {
                "id": "trig3_q1",
                "question": "What is the period of y = sin(x)?",
                "choices": ["π", "2π", "π/2", "4π"],
                "correct_answer": 1,
                "explanation": "The sine function completes one full cycle from 0 to 2π, so its period is 2π."
            },
            {
                "id": "trig3_q2",
                "question": "For y = 3sin(x), what is the amplitude?",
                "choices": ["1", "2", "3", "6"],
                "correct_answer": 2,
                "explanation": "The amplitude is the coefficient in front of the sine function, which is 3."
            },
            {
                "id": "trig3_q3",
                "question": "What is the period of y = sin(2x)?",
                "choices": ["π/2", "π", "2π", "4π"],
                "correct_answer": 1,
                "explanation": "The period is 2π/B where B is the coefficient of x. Here B = 2, so period = 2π/2 = π."
            },
            {
                "id": "trig3_q4",
                "question": "What is the range of y = cos(x)?",
                "choices": ["[0, 1]", "[-1, 1]", "[-π, π]", "All real numbers"],
                "correct_answer": 1,
                "explanation": "The cosine function oscillates between -1 and 1, so its range is [-1, 1]."
            },
            {
                "id": "trig3_q5",
                "question": "For y = sin(x) + 2, what is the vertical shift?",
                "choices": ["No shift", "Up 2 units", "Down 2 units", "Right 2 units"],
                "correct_answer": 1,
                "explanation": "The +2 outside the sine function shifts the graph vertically up by 2 units."
            },
            {
                "id": "trig3_q6",
                "question": "What is the amplitude of y = -4cos(x)?",
                "choices": ["-4", "4", "-1", "1"],
                "correct_answer": 1,
                "explanation": "Amplitude is always positive and is the absolute value of the coefficient: |-4| = 4."
            },
            {
                "id": "trig3_q7",
                "question": "For y = sin(x - π/2), what is the phase shift?",
                "choices": ["Left π/2", "Right π/2", "No shift", "Up π/2"],
                "correct_answer": 1,
                "explanation": "The form sin(x - C) shifts the graph right by C units, so it shifts right by π/2."
            },
            {
                "id": "trig3_q8",
                "question": "What is the period of y = cos(x/3)?",
                "choices": ["2π/3", "π", "3π", "6π"],
                "correct_answer": 3,
                "explanation": "The period is 2π/B where B = 1/3, so period = 2π/(1/3) = 6π."
            }
        ]
    },
    "calculus": {
        "calc-limits": [
            {
                "id": "calc1_q1",
                "question": "What is lim(x→3) (x² + 2x)?",
                "choices": ["9", "15", "6", "11"],
                "correct_answer": 1,
                "explanation": "Using direct substitution: (3)² + 2(3) = 9 + 6 = 15."
            },
            {
                "id": "calc1_q2",
                "question": "What is lim(x→2) (x² - 4)/(x - 2)?",
                "choices": ["0", "2", "4", "undefined"],
                "correct_answer": 2,
                "explanation": "Factor the numerator: (x + 2)(x - 2)/(x - 2) = x + 2. Then substitute: 2 + 2 = 4."
            },
            {
                "id": "calc1_q3",
                "question": "For a function to be continuous at x = a, which must be true?",
                "choices": ["f(a) exists only", "lim(x→a) f(x) exists only", "Both exist and are equal", "f'(a) exists"],
                "correct_answer": 2,
                "explanation": "A function is continuous at x = a if f(a) is defined, the limit exists, and lim(x→a) f(x) = f(a)."
            },
            {
                "id": "calc1_q4",
                "question": "What is lim(x→5) (2x - 3)?",
                "choices": ["5", "7", "10", "13"],
                "correct_answer": 1,
                "explanation": "Using direct substitution: 2(5) - 3 = 10 - 3 = 7."
            },
            {
                "id": "calc1_q5",
                "question": "What is lim(x→0) (x³ + 2x² - 5)?",
                "choices": ["-5", "0", "2", "undefined"],
                "correct_answer": 0,
                "explanation": "Using direct substitution: (0)³ + 2(0)² - 5 = 0 + 0 - 5 = -5."
            },
            {
                "id": "calc1_q6",
                "question": "What is lim(x→1) (x³ - 1)/(x - 1)?",
                "choices": ["0", "1", "3", "undefined"],
                "correct_answer": 2,
                "explanation": "Factor numerator: (x-1)(x²+x+1)/(x-1) = x²+x+1. Substitute x=1: 1+1+1 = 3."
            },
            {
                "id": "calc1_q7",
                "question": "Which type of discontinuity has a hole in the graph?",
                "choices": ["Jump discontinuity", "Removable discontinuity", "Infinite discontinuity", "Continuous"],
                "correct_answer": 1,
                "explanation": "A removable discontinuity creates a 'hole' in the graph where the function is undefined at a point but the limit exists."
            },
            {
                "id": "calc1_q8",
                "question": "What is lim(x→∞) (3x² + 2x)/(x² - 1)?",
                "choices": ["0", "2", "3", "∞"],
                "correct_answer": 2,
                "explanation": "For limits at infinity of rational functions, divide by highest power. The x² terms dominate, giving 3x²/x² = 3."
            }
        ],
        "calc-derivatives": [
            {
                "id": "calc2_q1",
                "question": "What is the derivative of f(x) = x⁴?",
                "choices": ["4x³", "x³", "4x⁴", "x⁵"],
                "correct_answer": 0,
                "explanation": "Using the power rule d/dx(xⁿ) = nxⁿ⁻¹, we get d/dx(x⁴) = 4x³."
            },
            {
                "id": "calc2_q2",
                "question": "What is f'(x) if f(x) = 3x² + 5x - 2?",
                "choices": ["6x + 5", "3x + 5", "6x - 2", "6x² + 5x"],
                "correct_answer": 0,
                "explanation": "Taking the derivative term by term: d/dx(3x²) = 6x, d/dx(5x) = 5, d/dx(-2) = 0, so f'(x) = 6x + 5."
            },
            {
                "id": "calc2_q3",
                "question": "What is the derivative of a constant?",
                "choices": ["1", "0", "The constant itself", "x"],
                "correct_answer": 1,
                "explanation": "The derivative of any constant is always 0, since constants don't change."
            },
            {
                "id": "calc2_q4",
                "question": "What is the derivative of f(x) = 7x?",
                "choices": ["0", "7", "7x", "x"],
                "correct_answer": 1,
                "explanation": "The derivative of cx (where c is a constant) is just c. So d/dx(7x) = 7."
            },
            {
                "id": "calc2_q5",
                "question": "Find f'(x) if f(x) = x⁵ - 3x³ + 2x",
                "choices": ["5x⁴ - 9x² + 2", "5x⁴ - 3x² + 2", "x⁴ - x² + x", "5x⁴ - 9x² + 2x"],
                "correct_answer": 0,
                "explanation": "Apply power rule to each term: d/dx(x⁵) = 5x⁴, d/dx(-3x³) = -9x², d/dx(2x) = 2, so f'(x) = 5x⁴ - 9x² + 2."
            },
            {
                "id": "calc2_q6",
                "question": "What is d/dx(√x)?",
                "choices": ["1/(2√x)", "2√x", "√x/2", "1/√x"],
                "correct_answer": 0,
                "explanation": "Rewrite as x^(1/2), then use power rule: d/dx(x^(1/2)) = (1/2)x^(-1/2) = 1/(2√x)."
            },
            {
                "id": "calc2_q7",
                "question": "Find the derivative of f(x) = 1/x²",
                "choices": ["-2/x³", "-1/x²", "2/x³", "-2x"],
                "correct_answer": 0,
                "explanation": "Rewrite as x^(-2), then use power rule: d/dx(x^(-2)) = -2x^(-3) = -2/x³."
            },
            {
                "id": "calc2_q8",
                "question": "If f(x) = 2x³ - 6x + 1, what is f'(2)?",
                "choices": ["6", "12", "18", "24"],
                "correct_answer": 2,
                "explanation": "First find f'(x) = 6x² - 6. Then substitute x=2: f'(2) = 6(4) - 6 = 24 - 6 = 18."
            }
        ],
        "calc-applications": [
            {
                "id": "calc3_q1",
                "question": "To find critical points of f(x), you need to solve:",
                "choices": ["f(x) = 0", "f'(x) = 0", "f''(x) = 0", "f(x) = f'(x)"],
                "correct_answer": 1,
                "explanation": "Critical points occur where the derivative equals zero or is undefined, so we solve f'(x) = 0."
            },
            {
                "id": "calc3_q2",
                "question": "If s(t) represents position, what does s'(t) represent?",
                "choices": ["Acceleration", "Velocity", "Distance", "Time"],
                "correct_answer": 1,
                "explanation": "The derivative of position with respect to time is velocity: v(t) = s'(t)."
            },
            {
                "id": "calc3_q3",
                "question": "Find the critical point(s) of f(x) = x² - 6x + 5",
                "choices": ["x = 0", "x = 3", "x = 5", "x = 6"],
                "correct_answer": 1,
                "explanation": "f'(x) = 2x - 6. Setting f'(x) = 0: 2x - 6 = 0, so x = 3."
            },
            {
                "id": "calc3_q4",
                "question": "What is the second derivative used to determine?",
                "choices": ["Velocity", "Concavity", "Position", "Critical points"],
                "correct_answer": 1,
                "explanation": "The second derivative f''(x) tells us about the concavity of the function (whether it curves up or down)."
            },
            {
                "id": "calc3_q5",
                "question": "If s(t) = 16t², what is the acceleration a(t)?",
                "choices": ["16t", "32t", "16", "32"],
                "correct_answer": 3,
                "explanation": "v(t) = s'(t) = 32t, then a(t) = v'(t) = 32."
            },
            {
                "id": "calc3_q6",
                "question": "A critical point is a maximum if:",
                "choices": ["f'(x) > 0", "f'(x) < 0", "f''(x) > 0", "f''(x) < 0"],
                "correct_answer": 3,
                "explanation": "At a critical point, if the second derivative f''(x) < 0, the function is concave down, indicating a maximum."
            },
            {
                "id": "calc3_q7",
                "question": "Find where f(x) = x³ - 3x² is increasing",
                "choices": ["x < 0 or x > 2", "0 < x < 2", "x > 0", "All x"],
                "correct_answer": 0,
                "explanation": "f'(x) = 3x² - 6x = 3x(x-2). f'(x) > 0 when x < 0 or x > 2, so f is increasing there."
            },
            {
                "id": "calc3_q8",
                "question": "What does it mean if f'(c) = 0 and f''(c) > 0?",
                "choices": ["Local maximum at c", "Local minimum at c", "Inflection point at c", "Neither max nor min"],
                "correct_answer": 1,
                "explanation": "If f'(c) = 0 (critical point) and f''(c) > 0 (concave up), then f has a local minimum at x = c."
            }
        ]
    }
}

