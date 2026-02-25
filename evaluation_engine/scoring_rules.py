"""
Scoring Rules Module
Contains logic for calculating per-question scores based on answer status
"""

from .constants import (
    MARKS_CORRECT,
    MARKS_WRONG,
    MARKS_SKIPPED,
    STATUS_CORRECT,
    STATUS_WRONG,
    STATUS_SKIPPED
)


class ScoringRules:
    """
    Handles scoring logic for individual questions
    """
    
    @staticmethod
    def calculate_question_score(answer_status: str) -> float:
        """
        Calculate score for a single question based on answer status
        
        Args:
            answer_status (str): Status of the answer - 'correct', 'wrong', or 'skipped'
            
        Returns:
            float: Score for the question
            
        Raises:
            ValueError: If invalid answer status is provided
        """
        answer_status = answer_status.lower().strip()
        
        if answer_status == STATUS_CORRECT:
            return MARKS_CORRECT
        elif answer_status == STATUS_WRONG:
            return MARKS_WRONG
        elif answer_status == STATUS_SKIPPED:
            return MARKS_SKIPPED
        else:
            raise ValueError(
                f"Invalid answer status: '{answer_status}'. "
                f"Expected one of: '{STATUS_CORRECT}', '{STATUS_WRONG}', '{STATUS_SKIPPED}'"
            )
    
    @staticmethod
    def get_scoring_breakdown(answer_status: str) -> dict:
        """
        Get detailed breakdown of scoring for a question
        
        Args:
            answer_status (str): Status of the answer
            
        Returns:
            dict: Dictionary containing status and score
        """
        score = ScoringRules.calculate_question_score(answer_status)
        
        return {
            "status": answer_status.lower().strip(),
            "score": score,
            "marks_awarded": score
        }
    
    @staticmethod
    def validate_answer_status(answer_status: str) -> bool:
        """
        Validate if the answer status is valid
        
        Args:
            answer_status (str): Status to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        valid_statuses = [STATUS_CORRECT, STATUS_WRONG, STATUS_SKIPPED]
        return answer_status.lower().strip() in valid_statuses


# Convenience function for quick scoring
def score_question(answer_status: str) -> float:
    """
    Quick function to score a single question
    
    Args:
        answer_status (str): Status of the answer
        
    Returns:
        float: Score for the question
    """
    return ScoringRules.calculate_question_score(answer_status)
