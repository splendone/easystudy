"""
Main entry point for the Teaching Assistant System
"""

from .exam_module.exam import ExamManager, Question, StudentAnswer


def main():
    """
    Main function to demonstrate the Teaching Assistant System
    """
    print("Welcome to the Teaching Assistant System!")
    print("=" * 50)
    
    # Initialize the exam manager
    exam_manager = ExamManager()
    
    # Example: Create a sample exam
    print("\nCreating a sample Mathematics exam...")
    math_exam = exam_manager.create_exam("Basic Mathematics", "Mathematics", 45)
    
    # Add sample questions
    q1 = Question(
        question_id=1,
        content="What is the value of π (pi) approximately?",
        question_type="multiple_choice",
        options=["3.14", "2.71", "1.41", "4.67"],
        correct_answer="3.14",
        points=5
    )
    
    q2 = Question(
        question_id=2,
        content="The square root of 16 is 4. True or False?",
        question_type="true_false",
        options=["True", "False"],
        correct_answer="True",
        points=5
    )
    
    q3 = Question(
        question_id=3,
        content="What is the derivative of x^3?",
        question_type="short_answer",
        correct_answer="3x^2",
        points=10
    )
    
    math_exam.add_question(q1)
    math_exam.add_question(q2)
    math_exam.add_question(q3)
    
    # Activate the exam
    math_exam.activate()
    
    print(f"Exam '{math_exam.title}' created with {len(math_exam.questions)} questions.")
    print(f"Duration: {math_exam.duration} minutes")
    print(f"Total possible points: {sum(q.points for q in math_exam.questions)}")
    
    # Simulate a student taking the exam
    print("\nSimulating student taking the exam...")
    student_answers = [
        StudentAnswer(question_id=1, answer="3.14", time_spent=60),
        StudentAnswer(question_id=2, answer="True", time_spent=45),
        StudentAnswer(question_id=3, answer="3x^2", time_spent=120)
    ]
    
    submission = exam_manager.submit_exam(math_exam.exam_id, "student_123", student_answers)
    
    if submission:
        print(f"\nExam submitted successfully!")
        print(f"Student ID: {submission.student_id}")
        print(f"Score: {submission.score:.2f}%")
        print(f"Grade: {submission.grade}")
        
        # Show detailed results
        print("\nDetailed Results:")
        for answer in submission.answers:
            question = next((q for q in math_exam.questions if q.question_id == answer.question_id), None)
            if question:
                is_correct = answer.answer.lower() == question.correct_answer.lower()
                status = "✓ Correct" if is_correct else f"✗ Incorrect (Correct: {question.correct_answer})"
                print(f"  Q{question.question_id}: {status} [Time: {answer.time_spent}s]")
    
    print("\n" + "=" * 50)
    print("Teaching Assistant System - Exam Module Demo Complete")


if __name__ == "__main__":
    main()