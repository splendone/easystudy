# Teaching Assistant System

A comprehensive system to assist with educational activities. This system includes various modules to help educators manage their teaching activities, starting with an exam module.

## Exam Module

The exam module provides functionality for creating, managing, and grading exams. It includes features for:

- Creating exams with multiple question types
- Managing questions (multiple choice, true/false, short answer, essay)
- Student exam submissions
- Automatic grading and scoring
- Performance tracking and analytics

### Features

- **Flexible Question Types**: Support for multiple choice, true/false, short answer, and essay questions
- **Exam Management**: Create, activate, deactivate, and manage exams
- **Automatic Grading**: Automatic scoring based on correct answers
- **Performance Tracking**: Track student performance and generate grades
- **Data Export/Import**: Export and import exam data in JSON format

### Usage Example

```python
from teaching_assistant_system.exam_module.exam import ExamManager, Question, StudentAnswer

# Create an exam manager
exam_manager = ExamManager()

# Create an exam
exam = exam_manager.create_exam("Mathematics Quiz 1", "Mathematics", 60)  # 60 minutes

# Add questions to the exam
q1 = Question(
    question_id=1,
    content="What is 2 + 2?",
    question_type="multiple_choice",
    options=["3", "4", "5", "6"],
    correct_answer="4",
    points=5
)

exam.add_question(q1)

# Activate the exam
exam.activate()

# Student takes the exam
student_answers = [
    StudentAnswer(question_id=1, answer="4", time_spent=30)
]

# Submit the exam
submission = exam_manager.submit_exam(exam.exam_id, "student_001", student_answers)

# Check results
print(f"Score: {submission.score}%")
print(f"Grade: {submission.grade}")
```

### Classes

- `Question`: Represents a single exam question
- `Exam`: Represents an exam with multiple questions
- `StudentAnswer`: Represents a student's answer to a question
- `ExamSubmission`: Represents a student's submission for an exam
- `ExamManager`: Manages exams, questions, and submissions

## Installation

To use the teaching assistant system, simply import the required modules:

```python
from teaching_assistant_system.exam_module.exam import ExamManager, Question, StudentAnswer
```

## Future Enhancements

- Additional modules (assignments, attendance, gradebook)
- Web interface
- Database integration
- Advanced analytics
- Question bank management
- Proctoring features