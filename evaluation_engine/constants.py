"""
Constants for the Evaluation Engine
Contains all marking rules and configuration for the assessment system
"""

# Marking Rules
MARKS_CORRECT = 1.0          # Full marks for correct answer
MARKS_WRONG = -0.25          # Negative marking for wrong answer
MARKS_SKIPPED = 0.0          # No marks for skipped question

# Question Configuration
TOTAL_QUESTIONS = 10         # Total questions in assessment
TIME_PER_QUESTION = 30       # Time in minutes per question

# Answer Status Types
STATUS_CORRECT = "correct"
STATUS_WRONG = "wrong"
STATUS_SKIPPED = "skipped"

# Evaluation Thresholds
PASSING_PERCENTAGE = 60.0    # Minimum percentage to pass
MAX_POSSIBLE_SCORE = 10.0    # Maximum score (all correct)
MIN_POSSIBLE_SCORE = -2.5    # Minimum score (all wrong)
