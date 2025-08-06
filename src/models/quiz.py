from pymongo import MongoClient
from typing import List, Dict, Any, Optional
from datetime import datetime
import os

# MongoDB connection
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client.video_quiz_db

class QuizModel:
    collection = db.quizzes
    
    @staticmethod
    def get_quiz_by_video_id(video_id: str) -> List[Dict[str, Any]]:
        """Get all quiz questions for a specific video"""
        return list(QuizModel.collection.find({"videoId": video_id}))
    
    @staticmethod
    def create_default_quizzes():
        """Create default quiz questions for demo video"""
        default_quizzes = [
            {
                "videoId": "demo_video",
                "timestamp": 25,  # 25% mark
                "question": "What is the main topic being discussed?",
                "options": ["Technology", "Science", "History", "Art"],
                "correctAnswer": "Technology"
            },
            {
                "videoId": "demo_video", 
                "timestamp": 50,  # 50% mark
                "question": "Which programming language is mentioned?",
                "options": ["Python", "JavaScript", "Java", "C++"],
                "correctAnswer": "JavaScript"
            },
            {
                "videoId": "demo_video",
                "timestamp": 75,  # 75% mark
                "question": "What is the key benefit discussed?",
                "options": ["Speed", "Efficiency", "Scalability", "Security"],
                "correctAnswer": "Scalability"
            }
        ]
        
        # Check if quizzes already exist
        existing = QuizModel.collection.find_one({"videoId": "demo_video"})
        if not existing:
            QuizModel.collection.insert_many(default_quizzes)
            print("Default quizzes created")

class UserResponseModel:
    collection = db.user_responses
    
    @staticmethod
    def create_response(user_id: str, quiz_id: str, selected_answer: str, 
                       is_correct: bool, response_time: int) -> str:
        """Create a new user response"""
        response = {
            "userId": user_id,
            "quizId": quiz_id,
            "selectedAnswer": selected_answer,
            "isCorrect": is_correct,
            "responseTime": response_time,
            "timestamp": datetime.utcnow()
        }
        result = UserResponseModel.collection.insert_one(response)
        return str(result.inserted_id)
    
    @staticmethod
    def get_user_score(user_id: str, video_id: str) -> Dict[str, Any]:
        """Get user's score for a specific video"""
        # Get all quiz IDs for the video
        quizzes = QuizModel.get_quiz_by_video_id(video_id)
        quiz_ids = [str(quiz['_id']) for quiz in quizzes]
        
        # Get user responses for these quizzes
        responses = list(UserResponseModel.collection.find({
            "userId": user_id,
            "quizId": {"$in": quiz_ids}
        }))
        
        total_questions = len(quiz_ids)
        correct_answers = sum(1 for response in responses if response['isCorrect'])
        
        return {
            "totalQuestions": total_questions,
            "correctAnswers": correct_answers,
            "percentage": (correct_answers / total_questions * 100) if total_questions > 0 else 0,
            "responses": responses
        }

