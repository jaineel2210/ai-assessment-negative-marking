"""
Evaluation Engine Package
AI Assessment Monitoring System - Negative Marking Module

This package handles the evaluation and scoring of candidate assessments
with negative marking support.
"""

from .constants import (
    MARKS_CORRECT,
    MARKS_WRONG,
    MARKS_SKIPPED,
    STATUS_CORRECT,
    STATUS_WRONG,
    STATUS_SKIPPED,
    TOTAL_QUESTIONS,
    TIME_PER_QUESTION,
    PASSING_PERCENTAGE
)

from .scoring_rules import ScoringRules, score_question
from .score_calculator import ScoreCalculator, calculate_final_score

__version__ = "1.0.0"
__all__ = [
    # Constants
    'MARKS_CORRECT',
    'MARKS_WRONG',
    'MARKS_SKIPPED',
    'STATUS_CORRECT',
    'STATUS_WRONG',
    'STATUS_SKIPPED',
    'TOTAL_QUESTIONS',
    'TIME_PER_QUESTION',
    'PASSING_PERCENTAGE',
    
    # Classes
    'ScoringRules',
    'ScoreCalculator',
    
    # Convenience Functions
    'score_question',
    'calculate_final_score'
]
