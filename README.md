# AI Assessment - Negative Marking System

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📋 Overview

This is the **Negative Marking System** module for the **AI Assessment Monitoring System** project. It implements a complete evaluation engine with negative marking support for automated candidate assessments.

## 🎯 Project Context

This module is part of the **AI Interview and Assessment Monitoring System** - Phase 2: AI Assessment Module. After completing the AI Interview phase, this system tests candidates based on their chosen domain (AI/ML, Web Development, Data Science, etc.).

### Assessment Rules
- **10 questions** per assessment (1st question: "Introduce yourself", 9 domain-specific questions)
- **30 minutes** per question
- **Negative marking**: -0.25 for wrong answers
- **Unique questions** for every candidate
- **Equal difficulty** across domains with gradual progression

## ⚙️ Scoring Rules

| Answer Type | Marks |
|------------|-------|
| ✅ Correct | +1.0 |
| ❌ Wrong | -0.25 |
| ⏭️ Skipped | 0.0 |

## 🗂️ Project Structure

```
backend/
│
├── evaluation_engine/
│   ├── __init__.py              # Package initialization
│   ├── constants.py             # Marking rules and configuration
│   ├── scoring_rules.py         # Per-question scoring logic
│   ├── score_calculator.py      # Final total score calculation
│   └── README.md                # Detailed module documentation
│
├── example_usage.py             # Working examples and demos
├── .gitignore                   # Git ignore file
└── README.md                    # This file
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-assessment-negative-marking.git
cd ai-assessment-negative-marking

# No external dependencies required - uses Python standard library only!
```

### Basic Usage

```python
from evaluation_engine import ScoreCalculator

# Candidate's answers for 10 questions
answer_statuses = [
    "correct",   # Q1 - Introduction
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

# Calculate scores
calculator = ScoreCalculator()
result = calculator.calculate_total_score(answer_statuses)

# Display results
print(f"Score: {result['total_score']}/10")
print(f"Percentage: {result['percentage']}%")
print(f"Result: {'PASSED' if result['is_passed'] else 'FAILED'}")
```

### Output:
```
Score: 6.5/10
Percentage: 65.0%
Result: PASSED
```

## 💡 Features

- ✅ **Per-question scoring** with negative marking
- ✅ **Final total score calculation** with statistics
- ✅ **Pass/fail determination** (60% threshold)
- ✅ **Detailed performance reports**
- ✅ **Question-wise breakdown**
- ✅ **Accuracy metrics**
- ✅ **Input validation** and error handling
- ✅ **Zero external dependencies**

## 📊 Score Calculation

```python
from evaluation_engine import calculate_final_score

# Quick score calculation
total = calculate_final_score(["correct"] * 7 + ["wrong"] * 2 + ["skipped"] * 1)
print(f"Total: {total}")  # Output: 6.5
```

## 📈 Performance Summary

```python
from evaluation_engine import ScoreCalculator

calculator = ScoreCalculator()
summary = calculator.get_performance_summary(answer_statuses)
print(summary)
```

**Output:**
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

## 🧪 Testing

Run the comprehensive example suite:

```bash
python example_usage.py
```

This will demonstrate:
1. Per-question scoring
2. Full assessment calculation
3. Performance summary generation
4. Different scoring scenarios
5. Question-wise breakdown

## 📖 Documentation

Detailed documentation is available in the [evaluation_engine/README.md](evaluation_engine/README.md) file.

## 🔧 API Reference

### Main Classes

#### `ScoringRules`
- `calculate_question_score(status)` - Calculate score for one question
- `get_scoring_breakdown(status)` - Get detailed breakdown
- `validate_answer_status(status)` - Validate answer status

#### `ScoreCalculator`
- `calculate_total_score(statuses)` - Calculate complete assessment
- `get_performance_summary(statuses)` - Generate readable report

### Constants

```python
MARKS_CORRECT = 1.0          # Full marks
MARKS_WRONG = -0.25          # Negative marking
MARKS_SKIPPED = 0.0          # No marks
TOTAL_QUESTIONS = 10         # Questions per assessment
PASSING_PERCENTAGE = 60.0    # Pass threshold
```

## 🎓 Use Cases

1. **AI Assessment Systems** - Automated evaluation with negative marking
2. **Online Testing Platforms** - Fair scoring with penalties
3. **Educational Systems** - Student assessment and grading
4. **Recruitment Tools** - Candidate evaluation and ranking
5. **Quiz Applications** - Competitive quizzing with negative marks

## 🛠️ Integration

This module integrates seamlessly with:
- AI/LLM evaluation systems (GPT, Claude, etc.)
- Assessment management platforms
- Candidate monitoring systems
- Reporting and analytics dashboards

## 📋 Requirements

- Python 3.7 or higher
- No external dependencies required

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Jaineel Pandya**
- Project: AI Interview and Assessment Monitoring System
- Module: Negative Marking System (Phase 2)

## 🔮 Future Enhancements

- [ ] Configurable marks per question
- [ ] Variable negative marking percentages
- [ ] Difficulty-based scoring
- [ ] Time-based bonus marks
- [ ] Category-wise scoring
- [ ] Export to PDF/JSON reports
- [ ] Database integration
- [ ] RESTful API wrapper

## 📞 Support

For questions, issues, or feature requests, please open an issue on GitHub.

---

**Made with ❤️ for fair and automated assessments**
