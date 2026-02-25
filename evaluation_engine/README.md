# Negative Marking System - Evaluation Engine

## Overview
This module implements the negative marking system for the AI Assessment Monitoring System. It handles scoring individual questions and calculating final assessment scores with negative marking.

## Scoring Rules
- **Correct Answer**: +1.0 marks
- **Wrong Answer**: -0.25 marks (Negative marking)
- **Skipped Question**: 0.0 marks

## Module Structure
```
backend/evaluation_engine/
├── __init__.py           # Package initialization
├── constants.py          # Marking rules and configuration
├── scoring_rules.py      # Per-question scoring logic
└── score_calculator.py   # Final total score calculation
```

## Components

### 1. constants.py
Contains all marking rules and configuration:
- `MARKS_CORRECT = 1.0` - Marks for correct answer
- `MARKS_WRONG = -0.25` - Negative marks for wrong answer
- `MARKS_SKIPPED = 0.0` - Marks for skipped question
- `TOTAL_QUESTIONS = 10` - Total questions in assessment
- `PASSING_PERCENTAGE = 60.0` - Minimum percentage to pass

### 2. scoring_rules.py
Handles per-question scoring:
- `ScoringRules.calculate_question_score(status)` - Calculate score for one question
- `score_question(status)` - Convenience function for quick scoring

### 3. score_calculator.py
Calculates final total scores:
- `ScoreCalculator.calculate_total_score(statuses)` - Complete score breakdown
- `ScoreCalculator.get_performance_summary(statuses)` - Human-readable summary
- `calculate_final_score(statuses)` - Quick total score calculation

## Usage Examples

### Example 1: Score a Single Question
```python
from evaluation_engine import score_question

score = score_question("correct")  # Returns: 1.0
score = score_question("wrong")    # Returns: -0.25
score = score_question("skipped")  # Returns: 0.0
```

### Example 2: Calculate Full Assessment Score
```python
from evaluation_engine import ScoreCalculator

# Candidate's answers for 10 questions
answer_statuses = [
    "correct",   # Q1
    "correct",   # Q2
    "wrong",     # Q3
    "correct",   # Q4
    "skipped",   # Q5
    "correct",   # Q6
    "wrong",     # Q7
    "correct",   # Q8
    "correct",   # Q9
    "correct"    # Q10
]

calculator = ScoreCalculator()
result = calculator.calculate_total_score(answer_statuses)

print(f"Total Score: {result['total_score']}")
print(f"Percentage: {result['percentage']}%")
print(f"Passed: {result['is_passed']}")
print(f"Correct: {result['statistics']['correct']}")
print(f"Wrong: {result['statistics']['wrong']}")
print(f"Skipped: {result['statistics']['skipped']}")
```

### Example 3: Generate Performance Summary
```python
from evaluation_engine import ScoreCalculator

answer_statuses = ["correct"] * 7 + ["wrong"] * 2 + ["skipped"] * 1

calculator = ScoreCalculator()
summary = calculator.get_performance_summary(answer_statuses)
print(summary)
```

Output:
```
=== Assessment Performance Summary ===
Total Score: 6.5/10.0
Percentage: 65.0%
Result: PASSED ✓

Question Statistics:
- Correct Answers: 7
- Wrong Answers: 2
- Skipped Questions: 1
- Questions Attempted: 9/10
- Accuracy: 77.78%

Negative Marking Applied: 2 × (-0.25) = -0.5
```

## Return Format

### calculate_total_score() Returns:
```python
{
    "total_score": 6.5,                    # Final score with negative marking
    "max_possible_score": 10.0,            # Maximum achievable score
    "percentage": 65.0,                    # Score percentage
    "is_passed": True,                     # Pass/Fail status
    "questions_attempted": 10,             # Number of questions attempted
    "total_questions": 10,                 # Total questions in assessment
    "statistics": {
        "correct": 7,                      # Correct answers count
        "wrong": 2,                        # Wrong answers count
        "skipped": 1,                      # Skipped questions count
        "attempted": 9,                    # Total attempted (correct + wrong)
        "accuracy": 77.78                  # Accuracy percentage
    },
    "question_wise_scores": [              # Individual question scores
        {"question_number": 1, "status": "correct", "score": 1.0},
        {"question_number": 2, "status": "wrong", "score": -0.25},
        ...
    ]
}
```

## Testing
Run the example file to see all features in action:
```bash
python example_usage.py
```

## Integration with Assessment System

This module can be integrated with your AI assessment system:

1. **After AI Evaluation**: Once the AI evaluates each answer, pass the statuses to this module
2. **Generate Report**: Use the performance summary for candidate reports
3. **Admin Dashboard**: Use the detailed breakdown for admin analytics
4. **Pass/Fail Decision**: Use the `is_passed` flag to determine candidate qualification

## Error Handling

The system includes validation:
- Invalid answer status raises `ValueError`
- Empty answer list raises `ValueError`
- Too many answers raises `ValueError`

Valid answer statuses: `"correct"`, `"wrong"`, `"skipped"` (case-insensitive)

## Future Enhancements
- Configurable marks per question
- Different negative marking percentages
- Question difficulty-based scoring
- Time-based bonus marks
- Category-wise scoring breakdown

## Support
For questions or issues, refer to the project documentation or contact the development team.
