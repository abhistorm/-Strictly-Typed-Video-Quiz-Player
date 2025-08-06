from flask import Blueprint, request, jsonify
from src.models.quiz import QuizModel, UserResponseModel
from bson import ObjectId
import json

quiz_bp = Blueprint('quiz', __name__)

class JSONEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, ObjectId):
            return str(o)
        return json.JSONEncoder.default(self, o)

@quiz_bp.route('/quiz/<video_id>', methods=['GET'])
def get_quiz_questions(video_id):
    """Get all quiz questions for a specific video"""
    try:
        quizzes = QuizModel.get_quiz_by_video_id(video_id)
        # Convert ObjectId to string for JSON serialization
        for quiz in quizzes:
            quiz['_id'] = str(quiz['_id'])
        
        return jsonify({
            "success": True,
            "data": quizzes
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@quiz_bp.route('/quiz/response', methods=['POST'])
def submit_quiz_response():
    """Submit a user's response to a quiz question"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['userId', 'quizId', 'selectedAnswer', 'responseTime']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    "success": False,
                    "error": f"Missing required field: {field}"
                }), 400
        
        # Get the quiz to check correct answer
        quiz = QuizModel.collection.find_one({"_id": ObjectId(data['quizId'])})
        if not quiz:
            return jsonify({
                "success": False,
                "error": "Quiz not found"
            }), 404
        
        # Check if answer is correct
        is_correct = data['selectedAnswer'] == quiz['correctAnswer']
        
        # Create response
        response_id = UserResponseModel.create_response(
            data['userId'],
            data['quizId'],
            data['selectedAnswer'],
            is_correct,
            data['responseTime']
        )
        
        return jsonify({
            "success": True,
            "data": {
                "responseId": response_id,
                "isCorrect": is_correct,
                "correctAnswer": quiz['correctAnswer']
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@quiz_bp.route('/quiz/score/<user_id>/<video_id>', methods=['GET'])
def get_user_score(user_id, video_id):
    """Get user's score for a specific video"""
    try:
        score_data = UserResponseModel.get_user_score(user_id, video_id)
        
        return jsonify({
            "success": True,
            "data": score_data
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@quiz_bp.route('/quiz/init', methods=['POST'])
def initialize_default_quizzes():
    """Initialize default quiz questions"""
    try:
        QuizModel.create_default_quizzes()
        return jsonify({
            "success": True,
            "message": "Default quizzes initialized"
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

