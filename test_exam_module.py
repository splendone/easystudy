"""
Test the Exam Module functionality
"""

from teaching_assistant_system.exam_module.exam import ExamManager, Question, StudentAnswer


def main():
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
    
    q2 = Question(
        question_id=2,
        content="The derivative of x^2 is 2x. True or False?",
        question_type="true_false",
        options=["True", "False"],
        correct_answer="True",
        points=10
    )
    
    q3 = Question(
        question_id=3,
        content="Solve for x: 2x + 5 = 15",
        question_type="short_answer",
        correct_answer="5",
        points=15
    )
    
    exam.add_question(q1)
    exam.add_question(q2)
    exam.add_question(q3)
    
    # Activate the exam
    exam.activate()
    
    print(f"Created exam: {exam.title}")
    print(f"Exam ID: {exam.exam_id}")
    print(f"Number of questions: {len(exam.questions)}")
    print(f"Duration: {exam.duration} minutes")
    print()
    
    # Simulate student taking the exam
    student_answers = [
        StudentAnswer(question_id=1, answer="4", time_spent=30),
        StudentAnswer(question_id=2, answer="True", time_spent=45),
        StudentAnswer(question_id=3, answer="5", time_spent=120)
    ]
    
    # Submit the exam
    submission = exam_manager.submit_exam(exam.exam_id, "student_001", student_answers)
    
    if submission:
        print(f"Exam submitted by student: {submission.student_id}")
        print(f"Score: {submission.score}%")
        print(f"Grade: {submission.grade}")
        print()
        
        # Show detailed results
        print("Detailed Results:")
        for answer in submission.answers:
            question = next((q for q in exam.questions if q.question_id == answer.question_id), None)
            if question:
                is_correct = answer.answer.lower() == question.correct_answer.lower()
                status = "✓ Correct" if is_correct else f"✗ Incorrect (Correct: {question.correct_answer})"
                print(f"  Q{question.question_id}: {status}")
    
    print()
    
    # List all exams
    print("All exams:")
    for e in exam_manager.list_exams():
        status = "Active" if e.is_active else "Inactive"
        print(f"  - {e.title} (ID: {e.exam_id}, Subject: {e.subject}, Status: {status})")
    
    print()
    
    # Export exam data
    exam_json = exam_manager.export_exam(exam.exam_id)
    print("Exported exam data:")
    print(exam_json)


if __name__ == "__main__":
    main()