"""
AI Chatbot Tutor - Provides intelligent math help
Uses context-aware responses based on subject and question patterns
"""

import re
from typing import Dict, List

class MathTutorBot:
    """AI-powered math tutor that provides intelligent responses"""
    
    def __init__(self):
        self.context_memory = []
        
    def get_response(self, question: str, subject: str, unit_id: str = None) -> Dict:
        """Generate intelligent response based on question and context"""
        question_lower = question.lower()
        
        # Context-aware greeting
        if any(word in question_lower for word in ['hi', 'hello', 'hey', 'help']):
            return self._greeting_response(subject)
        
        # Subject-specific help
        if subject == "algebra":
            return self._algebra_help(question_lower, unit_id)
        elif subject == "trigonometry":
            return self._trigonometry_help(question_lower, unit_id)
        elif subject == "calculus":
            return self._calculus_help(question_lower, unit_id)
        
        # General math help
        return self._general_math_help(question_lower)
    
    def _greeting_response(self, subject: str) -> Dict:
        """Friendly greeting with subject context"""
        subject_names = {
            "algebra": "Algebra",
            "trigonometry": "Trigonometry", 
            "calculus": "Calculus"
        }
        return {
            "response": f"Hello! 👋 I'm your AI Math Tutor. I'm here to help you with {subject_names.get(subject, 'math')}!\n\nYou can ask me:\n• How to solve a problem\n• Explanations of concepts\n• Tips for understanding topics\n• Step-by-step guidance\n\nWhat would you like to learn about?",
            "type": "greeting",
            "suggestions": [
                f"How do I solve {subject_names.get(subject, 'math')} problems?",
                "I'm stuck on a problem",
                "Can you explain the concept?",
                "Give me a study tip"
            ]
        }
    
    def _algebra_help(self, question: str, unit_id: str) -> Dict:
        """Algebra-specific intelligent responses"""
        
        # Linear equations
        if any(word in question for word in ['linear', 'solve', 'equation', 'x =', 'variable']):
            return {
                "response": "Let me help you with linear equations! 📐\n\n**Step-by-Step Approach:**\n\n1. **Isolate the variable**: Get x (or the variable) by itself on one side\n2. **Use inverse operations**: \n   - If something is added, subtract it\n   - If something is multiplied, divide it\n3. **Work backwards**: Undo operations in reverse order (PEMDAS backwards)\n4. **Check your answer**: Substitute back into original equation\n\n**Example:** 3x + 7 = 22\n- Subtract 7: 3x = 15\n- Divide by 3: x = 5\n- Check: 3(5) + 7 = 22 ✓\n\nTry applying these steps to your problem!",
                "type": "explanation",
                "suggestions": [
                    "What about equations with parentheses?",
                    "How do I handle negative numbers?",
                    "Show me another example"
                ]
            }
        
        # Quadratic equations
        if any(word in question for word in ['quadratic', 'factor', 'parabola', 'x²', 'squared']):
            return {
                "response": "Great question about quadratics! 🎯\n\n**Three Main Methods:**\n\n1. **Factoring** (fastest when possible)\n   - Find two numbers that multiply to c and add to b\n   - Example: x² + 5x + 6 = (x + 2)(x + 3)\n\n2. **Quadratic Formula** (always works!)\n   - x = (-b ± √(b² - 4ac)) / 2a\n   - Use when factoring is difficult\n\n3. **Completing the Square** (conceptual understanding)\n   - Helps understand parabola vertex\n\n**Quick Tip:** If you can factor easily, do it! Otherwise, quadratic formula is your reliable friend.\n\nWhich method would you like to explore more?",
                "type": "explanation",
                "suggestions": [
                    "When should I use each method?",
                    "Help me factor this problem",
                    "Explain the quadratic formula"
                ]
            }
        
        # Inequalities
        if any(word in question for word in ['inequality', 'greater', 'less than', '>', '<']):
            return {
                "response": "Inequalities are just like equations with one key rule! 📊\n\n**Key Rule:** When you multiply or divide by a **negative number**, flip the inequality sign!\n\n**Example:**\n- -2x < 10\n- Divide by -2: x > -5 (sign flipped!)\n\n**Why?** Think about it: -2 < -1 (true), but 2 > 1 (flipped!)\n\n**Otherwise:** Solve just like regular equations.\n\nRemember: The alligator eats the bigger number! 🐊",
                "type": "explanation",
                "suggestions": [
                    "What about compound inequalities?",
                    "Why do we flip the sign?",
                    "Give me practice tips"
                ]
            }
        
        return self._general_algebra_response()
    
    def _trigonometry_help(self, question: str, unit_id: str) -> Dict:
        """Trigonometry-specific intelligent responses"""
        
        # SOH-CAH-TOA
        if any(word in question for word in ['soh', 'cah', 'toa', 'sine', 'cosine', 'tangent', 'ratio']):
            return {
                "response": "Let's master SOH-CAH-TOA! 📐\n\n**The Magic Formula:**\n- **SOH**: Sin = Opposite / Hypotenuse\n- **CAH**: Cos = Adjacent / Hypotenuse  \n- **TOA**: Tan = Opposite / Adjacent\n\n**Pro Tip:** Always draw the triangle first!\n\n**Steps:**\n1. Draw the right triangle\n2. Label: hypotenuse (longest), opposite (across from angle), adjacent (next to angle)\n3. Choose the ratio based on what you know/need\n4. Plug in and solve!\n\n**Memory Trick:** Some Old Hippie Caught Another Hippie Tripping On Acid 😄\n\nWhat specific ratio are you working with?",
                "type": "explanation",
                "suggestions": [
                    "How do I know which ratio to use?",
                    "What's the hypotenuse again?",
                    "Practice problem please!"
                ]
            }
        
        # Special angles
        if any(word in question for word in ['30', '45', '60', 'special', 'angle', 'degree']):
            return {
                "response": "Special angles are your best friends! ⭐\n\n**The Big Three:**\n\n**30° (π/6):**\n- sin(30°) = 1/2\n- cos(30°) = √3/2\n- tan(30°) = 1/√3\n\n**45° (π/4):**\n- sin(45°) = √2/2\n- cos(45°) = √2/2\n- tan(45°) = 1\n\n**60° (π/3):**\n- sin(60°) = √3/2\n- cos(60°) = 1/2\n- tan(60°) = √3\n\n**Memory Trick:** Draw a 30-60-90 triangle with sides 1, √3, 2. The ratios follow!\n\nPractice these until they're automatic!",
                "type": "explanation",
                "suggestions": [
                    "How do I memorize these?",
                    "What about radians?",
                    "Unit circle explanation?"
                ]
            }
        
        # Identities
        if any(word in question for word in ['identity', 'pythagorean', 'sin²', 'cos²']):
            return {
                "response": "Trig identities are patterns that always work! 🔑\n\n**The Foundation:**\nsin²(θ) + cos²(θ) = 1\n\nThis is the **Pythagorean Identity** - memorize it!\n\n**How to use it:**\n- If you know sin(θ), find cos(θ): cos²(θ) = 1 - sin²(θ)\n- If you know cos(θ), find sin(θ): sin²(θ) = 1 - cos²(θ)\n\n**Other Key Identities:**\n- tan(θ) = sin(θ) / cos(θ)\n- Reciprocals: csc = 1/sin, sec = 1/cos, cot = 1/tan\n\n**Pro Tip:** Start with the Pythagorean identity and derive the others!\n\nWhich identity are you working with?",
                "type": "explanation",
                "suggestions": [
                    "Prove this identity",
                    "When do I use each one?",
                    "More identity examples"
                ]
            }
        
        return self._general_trig_response()
    
    def _calculus_help(self, question: str, unit_id: str) -> Dict:
        """Calculus-specific intelligent responses"""
        
        # Limits
        if any(word in question for word in ['limit', 'lim', 'approach', 'continuous']):
            return {
                "response": "Limits are about 'getting close to' a value! 🎯\n\n**Key Concept:**\nlim(x→a) f(x) means: What value does f(x) approach as x gets closer to a?\n\n**Three Methods:**\n\n1. **Direct Substitution** (try this first!)\n   - Just plug in the value\n   - If you get a number, done!\n\n2. **Factoring** (when you get 0/0)\n   - Factor numerator and denominator\n   - Cancel common terms\n   - Then substitute\n\n3. **L'Hôpital's Rule** (advanced)\n   - Take derivative of top and bottom\n   - When you have 0/0 or ∞/∞\n\n**Example:** lim(x→2) (x² - 4)/(x - 2)\n- Factor: (x + 2)(x - 2)/(x - 2) = x + 2\n- Substitute: 2 + 2 = 4\n\nWhat type of limit are you solving?",
                "type": "explanation",
                "suggestions": [
                    "What is 0/0?",
                    "Explain continuity",
                    "One-sided limits?"
                ]
            }
        
        # Derivatives
        if any(word in question for word in ['derivative', "f'", 'differentiate', 'slope', 'rate']):
            return {
                "response": "Derivatives measure how things change! 📊\n\n**Think of it as:** The slope of the tangent line at any point.\n\n**Power Rule** (use this 90% of the time!):\nd/dx(xⁿ) = n·xⁿ⁻¹\n\n**Examples:**\n- d/dx(x³) = 3x²\n- d/dx(x⁵) = 5x⁴\n- d/dx(x) = 1\n- d/dx(constant) = 0\n\n**Other Rules:**\n- **Sum Rule**: (f + g)' = f' + g'\n- **Product Rule**: (fg)' = f'g + fg'\n- **Chain Rule**: (f(g(x)))' = f'(g(x))·g'(x)\n\n**Pro Tip:** Master the power rule first - it's the foundation!\n\nWhat function do you need to differentiate?",
                "type": "explanation",
                "suggestions": [
                    "Explain the chain rule",
                    "When do I use product rule?",
                    "Practice derivatives"
                ]
            }
        
        # Applications
        if any(word in question for word in ['max', 'min', 'critical', 'optimization', 'extreme']):
            return {
                "response": "Finding maximums and minimums is calculus in action! 🏔️\n\n**The Process:**\n\n1. **Find f'(x)** (first derivative)\n2. **Set f'(x) = 0** and solve for x\n3. These are your **critical points**\n4. **Test each point:**\n   - Use second derivative test: f''(x)\n   - If f''(x) < 0: maximum ⛰️\n   - If f''(x) > 0: minimum 🕳️\n\n**Real-World Examples:**\n- Maximum profit\n- Minimum cost\n- Shortest distance\n- Largest area\n\n**Remember:** At a max or min, the slope (derivative) is zero!\n\nWhat are you trying to optimize?",
                "type": "explanation",
                "suggestions": [
                    "Second derivative test?",
                    "What about endpoints?",
                    "Real-world example"
                ]
            }
        
        return self._general_calculus_response()
    
    def _general_math_help(self, question: str) -> Dict:
        """General math assistance"""
        if any(word in question for word in ['stuck', 'help', "don't", 'understand', 'confused']):
            return {
                "response": "No worries - let's break it down together! 💪\n\n**When you're stuck:**\n\n1. **Read the problem slowly** - What is it asking?\n2. **Write down what you know** - List the given information\n3. **Identify the concept** - Which topic does this relate to?\n4. **Break it into steps** - Smaller pieces are easier!\n5. **Try a similar example** - Practice builds understanding\n\n**Remember:** Every expert was once a beginner. Making mistakes is part of learning!\n\n**Pro Tip:** Try explaining the problem out loud - it often helps clarify your thinking.\n\nWhat specific part is tricky for you?",
                "type": "encouragement",
                "suggestions": [
                    "Explain this concept",
                    "Give me a study tip",
                    "How do I practice better?"
                ]
            }
        
        return {
            "response": "I'm here to help with your math questions! 🎓\n\nI can assist with:\n• Step-by-step problem solving\n• Concept explanations\n• Study tips and strategies\n• Practice guidance\n\nTry asking something like:\n• 'How do I solve linear equations?'\n• 'Explain the quadratic formula'\n• 'I'm stuck on this problem'\n• 'Give me a study tip'\n\nWhat would you like to learn about?",
            "type": "general",
            "suggestions": [
                "How do I solve equations?",
                "Explain this concept",
                "I need practice tips",
                "Help me understand"
            ]
        }
    
    def _general_algebra_response(self) -> Dict:
        return {
            "response": "I can help with all things Algebra! 📐\n\nCommon topics:\n• Solving equations (linear, quadratic)\n• Factoring and expanding\n• Inequalities\n• Systems of equations\n• Graphing functions\n\nWhat specific algebra topic would you like help with?",
            "type": "general",
            "suggestions": [
                "Linear equations",
                "Quadratic equations",
                "Factoring help",
                "Inequalities"
            ]
        }
    
    def _general_trig_response(self) -> Dict:
        return {
            "response": "Trigonometry can be fun once you get it! 📐\n\nI can explain:\n• SOH-CAH-TOA and trig ratios\n• Special angles (30°, 45°, 60°)\n• Trig identities\n• Unit circle\n• Graphing trig functions\n\nWhat would you like to explore?",
            "type": "general",
            "suggestions": [
                "SOH-CAH-TOA help",
                "Special angles",
                "Trig identities",
                "Unit circle"
            ]
        }
    
    def _general_calculus_response(self) -> Dict:
        return {
            "response": "Calculus is all about change and motion! 📊\n\nKey areas:\n• Limits and continuity\n• Derivatives and differentiation\n• Applications (max/min, rates)\n• Integration (coming soon!)\n\nWhat calculus concept can I help with?",
            "type": "general",
            "suggestions": [
                "Explain limits",
                "How to find derivatives",
                "Finding max and min",
                "Applications of calculus"
            ]
        }


# Create singleton instance
math_tutor = MathTutorBot()


