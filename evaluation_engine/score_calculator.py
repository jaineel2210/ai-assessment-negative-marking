"""
Score Calculator Module
Contains logic for calculating final total scores and generating assessment reports
"""

from typing import List, Dict
from .scoring_rules import ScoringRules
from .constants import (
    TOTAL_QUESTIONS,
    MAX_POSSIBLE_SCORE,
    MIN_POSSIBLE_SCORE,
    PASSING_PERCENTAGE,
    STATUS_CORRECT,
    STATUS_WRONG,
    STATUS_SKIPPED
)


class ScoreCalculator:
    """
    Handles calculation of final scores and assessment statistics
    """
    
    def __init__(self):
        self.scoring_rules = ScoringRules()
    
    def calculate_total_score(self, answer_statuses: List[str]) -> Dict:
        """
        Calculate the final total score for all questions
        
        Args:
            answer_statuses (List[str]): List of answer statuses for all questions
            
        Returns:
            Dict: Complete score breakdown including total, percentage, and statistics
            
        Raises:
            ValueError: If answer_statuses list is invalid
        """
        if not answer_statuses:
            raise ValueError("Answer statuses list cannot be empty")
        
        if len(answer_statuses) > TOTAL_QUESTIONS:
            raise ValueError(
                f"Too many answers provided. Expected {TOTAL_QUESTIONS}, got {len(answer_statuses)}"
            )
        
        # Calculate individual question scores
        question_scores = []
        total_score = 0.0
        
        for idx, status in enumerate(answer_statuses, start=1):
            score = self.scoring_rules.calculate_question_score(status)
            question_scores.append({
                "question_number": idx,
                "status": status.lower().strip(),
                "score": score
            })
            total_score += score
        
        # Calculate statistics
        stats = self._calculate_statistics(answer_statuses)
        
        # Calculate percentage
        percentage = (total_score / MAX_POSSIBLE_SCORE) * 100 if MAX_POSSIBLE_SCORE > 0 else 0
        
        # Determine pass/fail
        is_passed = percentage >= PASSING_PERCENTAGE
        
        return {
            "total_score": round(total_score, 2),
            "max_possible_score": MAX_POSSIBLE_SCORE,
            "percentage": round(percentage, 2),
            "is_passed": is_passed,
            "questions_attempted": len(answer_statuses),
            "total_questions": TOTAL_QUESTIONS,
            "statistics": stats,
            "question_wise_scores": question_scores
        }
    
    def _calculate_statistics(self, answer_statuses: List[str]) -> Dict:
        """
        Calculate statistics from answer statuses
        
        Args:
            answer_statuses (List[str]): List of answer statuses
            
        Returns:
            Dict: Statistics including correct, wrong, and skipped counts
        """
        correct_count = 0
        wrong_count = 0
        skipped_count = 0
        
        for status in answer_statuses:
            status_clean = status.lower().strip()
            if status_clean == STATUS_CORRECT:
                correct_count += 1
            elif status_clean == STATUS_WRONG:
                wrong_count += 1
            elif status_clean == STATUS_SKIPPED:
                skipped_count += 1
        
        return {
            "correct": correct_count,
            "wrong": wrong_count,
            "skipped": skipped_count,
            "attempted": correct_count + wrong_count,
            "accuracy": round((correct_count / (correct_count + wrong_count) * 100), 2) 
                        if (correct_count + wrong_count) > 0 else 0
        }
    
    def get_performance_summary(self, answer_statuses: List[str]) -> str:
        """
        Generate a human-readable performance summary
        
        Args:
            answer_statuses (List[str]): List of answer statuses
            
        Returns:
            str: Performance summary text
        """
        result = self.calculate_total_score(answer_statuses)
        stats = result['statistics']
        
        summary = f"""
=== Assessment Performance Summary ===
Total Score: {result['total_score']}/{result['max_possible_score']}
Percentage: {result['percentage']}%
Result: {'PASSED ✓' if result['is_passed'] else 'FAILED ✗'}

Question Statistics:
- Correct Answers: {stats['correct']}
- Wrong Answers: {stats['wrong']}
- Skipped Questions: {stats['skipped']}
- Questions Attempted: {stats['attempted']}/{result['total_questions']}
- Accuracy: {stats['accuracy']}%

Negative Marking Applied: {stats['wrong']} × (-0.25) = {stats['wrong'] * -0.25}
"""
        return summary.strip()


# Convenience function for quick total calculation
def calculate_final_score(answer_statuses: List[str]) -> float:
    """
    Quick function to get just the total score
    
    Args:
        answer_statuses (List[str]): List of answer statuses
        
    Returns:
        float: Total score
    """
    calculator = ScoreCalculator()
    result = calculator.calculate_total_score(answer_statuses)
    return result['total_score']
