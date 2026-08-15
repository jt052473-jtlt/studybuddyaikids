"""
StudyBuddy AI Kids - Antigravity Agent Tutor Microservice
Provides Socratic hints, age-appropriate encouragement, and educational jokes for K-12 students.
"""

import random
from typing import Dict, List, Optional
from pydantic import BaseModel

class HintRequest(BaseModel):
    grade_band: str  # k-2, 3-5, 6-12
    question_text: str
    subject: str
    language: str = "en"
    attempt_count: int = 1

class JokeRequest(BaseModel):
    subject: str = "general"
    language: str = "en"

class AgentTutor:
    def __init__(self):
        self.jokes: Dict[str, List[str]] = {
            "math": [
                "Why was six afraid of seven? Because seven eight nine!",
                "Why did the triangle get mad at the circle? Because it was point-less!",
                "What is a math teacher's favorite place to vacation? Times Square!"
            ],
            "science": [
                "Why can't you trust atoms? Because they make up everything!",
                "What did one cell say to his sister cell when she stepped on his toe? Mitosis!",
                "Why did the computer go to the doctor? Because it had a virus!"
            ],
            "general": [
                "Why did the teddy bear say no to dessert? Because it was already stuffed!",
                "What do you call a sleeping dinosaur? A dino-snore!",
                "Why did the banana go to the doctor? Because it wasn't peeling well!"
            ]
        }

    def generate_socratic_hint(self, request: HintRequest) -> str:
        """Generates age-adapted Socratic guidance without giving away the direct answer."""
        band = request.grade_band.lower()
        
        if band == "k-2":
            prefix = "Let's think together! 🌟 "
            suffix = " You've got this!"
        elif band == "3-5":
            prefix = "Good try! Let's break it down: "
            suffix = " Take another look!"
        else:
            prefix = "Hint: Consider the core underlying principle here. "
            suffix = " Think step-by-step!"

        base_hint = f"Look closely at what the question is asking: '{request.question_text[:40]}...'."
        return f"{prefix}{base_hint}{suffix}"

    def get_educational_joke(self, request: JokeRequest) -> str:
        subj = request.subject.lower()
        pool = self.jokes.get(subj, self.jokes["general"])
        return random.choice(pool)


tutor = AgentTutor()

if __name__ == "__main__":
    print("Agent Tutor initialized.")
    sample_hint = tutor.generate_socratic_hint(
        HintRequest(grade_band="3-5", question_text="What is 5 x 6?", subject="math")
    )
    print("Sample Hint:", sample_hint)
    print("Sample Joke:", tutor.get_educational_joke(JokeRequest(subject="science")))
