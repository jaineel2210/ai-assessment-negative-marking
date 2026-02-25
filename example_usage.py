"""
Example Usage of Evaluation Engine
Demonstrates how to use the negative marking system
"""

from evaluation_engine import (
    ScoreCalculator,
    ScoringRules,
    score_question,
    calculate_final_score
)


def example_basic_usage():
    """Example 1: Basic per-question scoring"""
    print("=" * 50)
    print("Example 1: Per-Question Scoring")
    print("=" * 50)
    
    # Score individual questions
    correct_score = score_question("correct")
    wrong_score = score_question("wrong")
    skipped_score = score_question("skipped")
    
    print(f"Correct answer score: {correct_score}")
    print(f"Wrong answer score: {wrong_score}")
    print(f"Skipped answer score: {skipped_score}")
    print()


def example_full_assessment():
    """Example 2: Complete assessment scoring"""
    print("=" * 50)
    print("Example 2: Full Assessment Calculation")
    print("=" * 50)
    
    # Sample assessment with 10 questions
    # Candidate answered: 7 correct, 2 wrong, 1 skipped
    answer_statuses = [
        "correct",   # Q1
        "correct",   # Q2
        "wrong",     # Q3
        "correct",   # Q4
        "correct",   # Q5
        "skipped",   # Q6
        "correct",   # Q7
        "wrong",     # Q8
        "correct",   # Q9
        "correct"    # Q10
    ]
    
    calculator = ScoreCalculator()
    result = calculator.calculate_total_score(answer_statuses)
    
    print(f"Total Score: {result['total_score']}/{result['max_possible_score']}")
    print(f"Percentage: {result['percentage']}%")
    print(f"Result: {'PASSED' if result['is_passed'] else 'FAILED'}")
    print(f"\nStatistics:")
    print(f"  Correct: {result['statistics']['correct']}")
    print(f"  Wrong: {result['statistics']['wrong']}")
    print(f"  Skipped: {result['statistics']['skipped']}")
    print(f"  Accuracy: {result['statistics']['accuracy']}%")
    print()


def example_performance_summary():
    """Example 3: Generate performance summary"""
    print("=" * 50)
    print("Example 3: Performance Summary Report")
    print("=" * 50)
    
    # Another candidate's assessment
    answer_statuses = [
        "correct",   # Q1 - Introduction
        "correct",   # Q2
        "correct",   # Q3
        "wrong",     # Q4
        "correct",   # Q5
        "wrong",     # Q6
        "correct",   # Q7
        "skipped",   # Q8
        "correct",   # Q9
        "correct"    # Q10
    ]
    
    calculator = ScoreCalculator()
    summary = calculator.get_performance_summary(answer_statuses)
    print(summary)
    print()


def example_different_scenarios():
    """Example 4: Different scoring scenarios"""
    print("=" * 50)
    print("Example 4: Different Scenarios")
    print("=" * 50)
    
    scenarios = {
        "Perfect Score": ["correct"] * 10,
        "All Wrong": ["wrong"] * 10,
        "All Skipped": ["skipped"] * 10,
        "Mixed Performance": ["correct"] * 5 + ["wrong"] * 3 + ["skipped"] * 2
    }
    
    for scenario_name, statuses in scenarios.items():
        total = calculate_final_score(statuses)
        print(f"{scenario_name}: {total} marks")
    
    print()


def example_question_wise_breakdown():
    """Example 5: Question-wise score breakdown"""
    print("=" * 50)
    print("Example 5: Question-wise Breakdown")
    print("=" * 50)
    
    answer_statuses = [
        "correct", "wrong", "correct", "skipped", "correct",
        "correct", "wrong", "correct", "correct", "wrong"
    ]
    
    calculator = ScoreCalculator()
    result = calculator.calculate_total_score(answer_statuses)
    
    print("Question-wise scores:")
    for q in result['question_wise_scores']:
        print(f"  Q{q['question_number']}: {q['status']:8} → {q['score']:+.2f} marks")
    
    print(f"\nFinal Total: {result['total_score']} marks")
    print()


if __name__ == "__main__":
    # Run all examples
    example_basic_usage()
    example_full_assessment()
    example_performance_summary()
    example_different_scenarios()
    example_question_wise_breakdown()
    
    print("=" * 50)
    print("All examples completed successfully!")
    print("=" * 50)
