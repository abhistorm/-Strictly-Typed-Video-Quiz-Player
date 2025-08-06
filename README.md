# Video Quiz Player - Interactive Learning Platform

A full-stack MERN application with TypeScript that creates an interactive video learning experience by pausing videos at specific timestamps to display quiz questions. Built as part of the MERN + TypeScript Final Assignments.

## 🚀 Live Demo

- **Frontend + Backend**: https://github.com/abhistorm/-Strictly-Typed-Video-Quiz-Player
- **GitHub Repository**: This repository contains the complete source code

## 📋 Assignment Requirements
<img width="1521" height="878" alt="image" src="https://github.com/user-attachments/assets/c597fc53-ce39-4d32-a77e-771b8862f899" />
<img width="1158" height="871" alt="image" src="https://github.com/user-attachments/assets/4295c3aa-a95c-41d6-bc87-20ee1f25a8e3" />
<img width="1063" height="897" alt="image" src="https://github.com/user-attachments/assets/d37dcc6f-429b-43c1-aaa3-f8b2c20c5e5f" />



This project fulfills the **"Strictly Typed Video Quiz Player"** assignment with the following requirements:

- ✅ Pauses video at 25%, 50%, 75% timestamps to show quizzes
- ✅ Logs user responses (question ID, correctness, timestamp) to MongoDB
- ✅ Uses TypeScript interfaces for quizzes and API responses
- ✅ Calculates and displays live score updates
- ✅ Full-stack deployment with React frontend and Flask backend

## 🛠 Technology Stack

### Frontend
- **React 18** with TypeScript (JSX)
- **Vite** for build tooling and development server
- **Tailwind CSS** for styling
- **shadcn/ui** components for consistent UI design
- **Lucide React** for icons

### Backend
- **Flask** (Python) with CORS enabled
- **PyMongo** for MongoDB integration
- **RESTful API** design with proper error handling

### Database
- **MongoDB** for storing quiz questions and user responses
- Collections: `quizzes`, `user_responses`

### Deployment
- **Cloud Platform** for full-stack deployment
- Integrated frontend and backend serving

## 🏗 Architecture

### Database Schema

#### Quiz Collection
```typescript
interface QuizQuestion {
  _id: string;
  videoId: string;
  timestamp: number; // 25, 50, or 75 for percentage marks
  question: string;
  options: string[];
  correctAnswer: string;
}
```

#### User Response Collection
```typescript
interface UserResponse {
  _id: string;
  userId: string;
  quizId: string;
  selectedAnswer: string;
  isCorrect: boolean;
  responseTime: number; // in milliseconds
  timestamp: Date;
}
```

### API Endpoints

#### GET `/api/quiz/:videoId`
Retrieves all quiz questions for a specific video.

**Response:**
```typescript
{
  success: boolean;
  data: QuizQuestion[];
}
```

#### POST `/api/quiz/response`
Submits a user's response to a quiz question.

**Request Body:**
```typescript
{
  userId: string;
  quizId: string;
  selectedAnswer: string;
  responseTime: number;
}
```

**Response:**
```typescript
{
  success: boolean;
  data: {
    responseId: string;
    isCorrect: boolean;
    correctAnswer: string;
  };
}
```

#### GET `/api/quiz/score/:userId/:videoId`
Retrieves the current score for a user on a specific video.

**Response:**
```typescript
{
  success: boolean;
  data: {
    totalQuestions: number;
    correctAnswers: number;
    percentage: number;
    responses: UserResponse[];
  };
}
```

#### POST `/api/quiz/init`
Initializes default quiz questions for the demo video.

## 🎯 Key TypeScript Features

### 1. Strict Interface Definitions
All data structures are strictly typed with TypeScript interfaces, ensuring type safety across the application:

```typescript
interface VideoPlayerProps {
  videoUrl: string;
  videoId: string;
  userId: string;
}

interface QuizOverlayProps {
  quiz: QuizQuestion;
  onAnswer: (answer: string, responseTime: number) => void;
  onClose: () => void;
}
```

### 2. Type-Safe API Responses
API responses are typed to ensure consistent data handling:

```typescript
interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
}
```

### 3. Enum-like Types
Event types and other constants use union types for better type safety:

```typescript
type EventType = 'blur' | 'focus';
type QuizTimestamp = 25 | 50 | 75;
```

## 🎮 Features

### Interactive Video Player
- Custom video controls with play/pause functionality
- Progress bar with seek capability
- Volume control
- Automatic quiz triggering at specific timestamps

### Quiz System
- Modal overlay that pauses video during quiz
- Multiple choice questions with radio button selection
- Response time tracking
- Immediate feedback on answer correctness

### Real-time Scoring
- Live score calculation and display
- Progress tracking (completed quizzes vs total)
- Percentage-based scoring system

### User Management
- Configurable user ID system
- Session-based quiz tracking
- Response history storage

## 🚀 Getting Started

### Prerequisites
- Node.js 18+ and npm/pnpm
- Python 3.11+ with pip
- MongoDB (local or Atlas)

### Local Development

1. **Clone the repository**
```bash
git clone <repository-url>
cd video-quiz-backend
```

2. **Backend Setup**
```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the Flask server
python src/main.py
```

3. **Frontend Setup**
```bash
cd ../video-quiz-player

# Install dependencies
npm install

# Start development server
npm run dev
```

4. **Environment Configuration**
- Set `MONGO_URI` environment variable for MongoDB connection
- Default: `mongodb://localhost:27017/`

### Production Deployment

1. **Build Frontend**
```bash
cd video-quiz-player
npm run build
```

2. **Copy to Flask Static Directory**
```bash
cp -r dist/* ../video-quiz-backend/src/static/
```

3. **Deploy to Cloud Platform**
The application is configured for deployment on cloud platforms with automatic static file serving.

## 📱 Usage

1. **Access the Application**
   - Open the deployed URL or local development server
   - Enter a User ID in the settings panel

2. **Watch and Learn**
   - Click play to start the demo video
   - Video will automatically pause at 25%, 50%, and 75% marks
   - Answer the quiz questions that appear

3. **Track Progress**
   - View your live score in the bottom panel
   - See completed quiz count and percentage
   - All responses are logged to the database

## 🧪 Testing

The application includes comprehensive error handling and validation:

- **Frontend**: Input validation and API error handling
- **Backend**: Request validation and database error handling
- **Database**: Schema validation and connection error handling

## 📊 Performance Features

- **Lazy Loading**: Components load only when needed
- **Optimized Builds**: Vite provides optimized production builds
- **Efficient State Management**: React hooks for minimal re-renders
- **Database Indexing**: MongoDB collections optimized for queries

## 🔒 Security Features

- **CORS Configuration**: Proper cross-origin request handling
- **Input Validation**: Server-side validation of all inputs
- **Error Handling**: Secure error messages without sensitive data exposure
- **Type Safety**: TypeScript prevents runtime type errors

## 🤝 Contributing

This project was built as part of an academic assignment. The code demonstrates:

- Modern React development with TypeScript
- RESTful API design principles
- MongoDB integration patterns
- Full-stack deployment strategies
- Interactive media application development

## 📄 License

This project is part of academic coursework and is provided for educational purposes.

## 🙏 Acknowledgments

- Built using the MERN stack with TypeScript
- UI components from shadcn/ui
- Icons from Lucide React
- Video sample from Creative Commons sources
- Deployed on Cloud Platform

---

**Author**: Abhinav Gupta 
**Assignment**: MERN + TypeScript Final Assignments  
**Date**: August 2025

