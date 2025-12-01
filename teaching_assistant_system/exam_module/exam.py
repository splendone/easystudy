"""
Exam Module - Core functionality for managing exams
"""

from datetime import datetime
from typing import List, Dict, Optional
import json


class Question:
    """Represents a single exam question"""
    
    def __init__(self, question_id: int, content: str, question_type: str, 
                 options: List[str] = None, correct_answer: str = None, 
                 points: int = 1):
        self.question_id = question_id
        self.content = content
        self.question_type = question_type  # 'multiple_choice', 'true_false', 'short_answer', 'essay'
        self.options = options or []
        self.correct_answer = correct_answer
        self.points = points
        self.created_at = datetime.now()
    
    def to_dict(self):
        """Convert question to dictionary for serialization"""
        return {
            'question_id': self.question_id,
            'content': self.content,
            'question_type': self.question_type,
            'options': self.options,
            'correct_answer': self.correct_answer,
            'points': self.points,
            'created_at': self.created_at.isoformat()
        }


class Exam:
    """Represents an exam with multiple questions"""
    
    def __init__(self, exam_id: int, title: str, subject: str, duration: int, 
                 questions: List[Question] = None):
        self.exam_id = exam_id
        self.title = title
        self.subject = subject
        self.duration = duration  # in minutes
        self.questions = questions or []
        self.created_at = datetime.now()
        self.is_active = False
    
    def add_question(self, question: Question):
        """Add a question to the exam"""
        self.questions.append(question)
    
    def remove_question(self, question_id: int):
        """Remove a question from the exam by ID"""
        self.questions = [q for q in self.questions if q.question_id != question_id]
    
    def activate(self):
        """Activate the exam for students to take"""
        self.is_active = True
    
    def deactivate(self):
        """Deactivate the exam"""
        self.is_active = False
    
    def to_dict(self):
        """Convert exam to dictionary for serialization"""
        return {
            'exam_id': self.exam_id,
            'title': self.title,
            'subject': self.subject,
            'duration': self.duration,
            'questions': [q.to_dict() for q in self.questions],
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active
        }


class StudentAnswer:
    """Represents a student's answer to a question"""
    
    def __init__(self, question_id: int, answer: str, time_spent: int = 0):
        self.question_id = question_id
        self.answer = answer
        self.time_spent = time_spent  # in seconds
        self.answered_at = datetime.now()


class ExamSubmission:
    """Represents a student's submission for an exam"""
    
    def __init__(self, submission_id: int, exam_id: int, student_id: str, 
                 answers: List[StudentAnswer] = None):
        self.submission_id = submission_id
        self.exam_id = exam_id
        self.student_id = student_id
        self.answers = answers or []
        self.submitted_at = datetime.now()
        self.score = 0.0
        self.grade = None
    
    def add_answer(self, answer: StudentAnswer):
        """Add a student's answer to the submission"""
        self.answers.append(answer)
    
    def calculate_score(self, exam: Exam):
        """Calculate the score based on correct answers"""
        total_points = 0
        earned_points = 0
        
        for question in exam.questions:
            total_points += question.points
            
            # Find the student's answer for this question
            student_answer = next((ans for ans in self.answers if ans.question_id == question.question_id), None)
            
            if student_answer and student_answer.answer.lower() == question.correct_answer.lower():
                earned_points += question.points
        
        if total_points > 0:
            self.score = (earned_points / total_points) * 100
        else:
            self.score = 0
        
        # Assign letter grade
        if self.score >= 90:
            self.grade = 'A'
        elif self.score >= 80:
            self.grade = 'B'
        elif self.score >= 70:
            self.grade = 'C'
        elif self.score >= 60:
            self.grade = 'D'
        else:
            self.grade = 'F'
    
    def to_dict(self):
        """Convert submission to dictionary for serialization"""
        return {
            'submission_id': self.submission_id,
            'exam_id': self.exam_id,
            'student_id': self.student_id,
            'answers': [{'question_id': a.question_id, 'answer': a.answer, 
                        'time_spent': a.time_spent, 'answered_at': a.answered_at.isoformat()} 
                       for a in self.answers],
            'submitted_at': self.submitted_at.isoformat(),
            'score': self.score,
            'grade': self.grade
        }


class ExamManager:
    """Manages exams, questions, and submissions"""
    
    def __init__(self):
        self.exams: Dict[int, Exam] = {}
        self.submissions: Dict[int, ExamSubmission] = {}
        self.next_exam_id = 1
        self.next_submission_id = 1
    
    def create_exam(self, title: str, subject: str, duration: int) -> Exam:
        """Create a new exam"""
        exam = Exam(self.next_exam_id, title, subject, duration)
        self.exams[self.next_exam_id] = exam
        self.next_exam_id += 1
        return exam
    
    def get_exam(self, exam_id: int) -> Optional[Exam]:
        """Get an exam by ID"""
        return self.exams.get(exam_id)
    
    def list_exams(self) -> List[Exam]:
        """List all exams"""
        return list(self.exams.values())
    
    def submit_exam(self, exam_id: int, student_id: str, answers: List[StudentAnswer]) -> Optional[ExamSubmission]:
        """Submit answers for an exam"""
        exam = self.get_exam(exam_id)
        if not exam or not exam.is_active:
            return None
        
        submission = ExamSubmission(self.next_submission_id, exam_id, student_id, answers)
        self.submissions[self.next_submission_id] = submission
        self.next_submission_id += 1
        
        # Calculate the score
        submission.calculate_score(exam)
        
        return submission
    
    def get_student_results(self, student_id: str) -> List[ExamSubmission]:
        """Get all exam results for a student"""
        return [sub for sub in self.submissions.values() if sub.student_id == student_id]
    
    def get_exam_results(self, exam_id: int) -> List[ExamSubmission]:
        """Get all results for a specific exam"""
        return [sub for sub in self.submissions.values() if sub.exam_id == exam_id]
    
    def export_exam(self, exam_id: int) -> str:
        """Export exam data as JSON string"""
        exam = self.get_exam(exam_id)
        if exam:
            return json.dumps(exam.to_dict(), indent=2)
        return None
    
    def import_exam(self, exam_data: str) -> Optional[Exam]:
        """Import exam from JSON string"""
        try:
            data = json.loads(exam_data)
            questions = []
            for q_data in data['questions']:
                question = Question(
                    q_data['question_id'],
                    q_data['content'],
                    q_data['question_type'],
                    q_data['options'],
                    q_data['correct_answer'],
                    q_data['points']
                )
                questions.append(question)
            
            exam = Exam(
                data['exam_id'],
                data['title'],
                data['subject'],
                data['duration'],
                questions
            )
            exam.created_at = datetime.fromisoformat(data['created_at'])
            exam.is_active = data['is_active']
            
            # Update next exam ID to avoid conflicts
            if data['exam_id'] >= self.next_exam_id:
                self.next_exam_id = data['exam_id'] + 1
            
            self.exams[data['exam_id']] = exam
            return exam
        except Exception as e:
            print(f"Error importing exam: {e}")
            return None