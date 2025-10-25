# Math Lessons - Free Online Learning Platform

A social good initiative providing free online lessons for Math subjects including Algebra, Trigonometry, and Calculus with interactive practice problems and progress tracking.

## Features

- 📚 **Comprehensive Lessons**: Clear explanations with examples for Algebra, Trigonometry, and Calculus
- ✍️ **64 Practice Problems**: 8 multiple-choice questions per unit to reinforce learning
- ✓ **Instant Feedback**: Get detailed explanations for every problem
- 👁 **Check Answers**: Option to peek at solutions before submitting (tracked separately)
- 🤖 **AI Chatbot Tutor**: Real-time AI assistant answers questions and explains concepts
- 💡 **AI Study Tips**: 5 AI-powered learning strategies per subject
- 📈 **Progress Tracking**: Detailed analytics with charts and graphs showing your performance
- 💾 **Granular Metrics**: Tracks solved, correct, incorrect, AND answer-checking behavior
- 🎓 **100% Free**: Quality math education accessible to everyone
- 🚀 **Self-Paced**: Learn at your own speed, anytime, anywhere
- 🌍 **Social Impact**: Saves families $500-1000/month in tutoring costs

## Tech Stack

**Frontend:**
- React 18
- React Router for navigation
- Axios for API calls
- Recharts for data visualization
- Vite for fast development

**Backend:**
- FastAPI (Python)
- No database (all data in Python dictionaries)
- Mock authentication

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Installation & Running

You can run the application using the provided shell scripts:

#### Option 1: Run Everything Together (Recommended)

```bash
chmod +x run-all.sh run-backend.sh run-frontend.sh
./run-all.sh
```

This will start both the backend and frontend servers concurrently.

#### Option 2: Run Backend and Frontend Separately

**Terminal 1 - Backend:**
```bash
chmod +x run-backend.sh
./run-backend.sh
```

**Terminal 2 - Frontend:**
```bash
chmod +x run-frontend.sh
./run-frontend.sh
```

### Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Project Structure

```
My-Social-Good-Application/
├── backend/
│   ├── main.py              # FastAPI app with all endpoints
│   ├── lessons.py           # Lesson content data
│   ├── problems.py          # Practice problems data
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── pages/          # All page components
│   │   │   ├── Home.jsx
│   │   │   ├── SignUp.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Algebra.jsx
│   │   │   ├── Trigonometry.jsx
│   │   │   ├── Calculus.jsx
│   │   │   └── StudentProgress.jsx
│   │   ├── components/     # Reusable components
│   │   │   ├── Navigation.jsx
│   │   │   ├── LessonContent.jsx
│   │   │   ├── PracticeProblem.jsx
│   │   │   └── ProgressChart.jsx
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── package.json
│   └── vite.config.js
├── run-all.sh              # Run both servers
├── run-backend.sh          # Run backend only
└── run-frontend.sh         # Run frontend only
```

## How It Works

### User Flow

1. **Home Page**: Landing page with information about available subjects
2. **Sign Up**: Simple registration with name and email (mock authentication)
3. **Dashboard**: Select which subject to study
4. **Subject Pages**: 
   - View lesson content organized by units
   - Solve practice problems (multiple choice)
   - Get instant feedback with explanations
   - Option to check answers before submitting
5. **Progress Page**: View detailed analytics with charts showing:
   - Total problems solved
   - Correct vs incorrect answers
   - Problems where answers were checked
   - Success rate per subject
   - Visual graphs and charts

### Subject Coverage

**Algebra:**
- Algebra 1: Linear Equations and Inequalities (3 problems)
- Algebra 2: Quadratic Equations and Functions (3 problems)

**Trigonometry:**
- Trigonometric Ratios and Right Triangles (3 problems)
- Trigonometric Identities (3 problems)
- Graphs of Trigonometric Functions (3 problems)

**Calculus:**
- Limits and Continuity (3 problems)
- Derivatives and Differentiation (3 problems)
- Applications of Derivatives (3 problems)

## API Endpoints

- `GET /api/lessons/{subject}` - Get lesson content for a subject
- `GET /api/problems/{subject}` - Get practice problems for a subject (8 per unit)
- `GET /api/study-tips/{subject}` - Get AI-generated study tips
- `POST /api/chat` - AI chatbot tutor for real-time help (NEW!)
- `POST /api/validate` - Validate a user's answer
- `POST /api/signup` - Mock signup validation

## Local Storage

The application uses browser localStorage to store:
- User information (name, email)
- Progress data (solved problems, correct/incorrect answers, checked answers)

No server-side database is required.

## Development

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

### Frontend Development

```bash
cd frontend
npm run dev
```

## Contributing

This is a social good initiative. Contributions are welcome to:
- Add more subjects
- Create additional practice problems
- Improve UI/UX
- Add more visualization options
- Enhance lesson content

## License

This project is open source and available for educational purposes.

## Acknowledgments

Built with the goal of making quality math education accessible to everyone, free of charge.

