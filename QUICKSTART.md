# Quick Start Guide

## Get Started in 3 Steps

### Step 1: Make Scripts Executable (One-time setup)
```bash
chmod +x run-all.sh run-backend.sh run-frontend.sh
```

### Step 2: Start the Application
```bash
./run-all.sh
```

This will:
- Create a Python virtual environment (if needed)
- Install backend dependencies
- Install frontend dependencies (if needed)
- Start both servers

### Step 3: Open Your Browser
Navigate to: **http://localhost:5173**

## What to Expect

### First Time Setup
The first run will take 2-3 minutes as it:
- Creates Python virtual environment
- Installs FastAPI and dependencies
- Installs React and dependencies

### Subsequent Runs
Future runs will be faster (< 30 seconds) as dependencies are cached.

## Application URLs

- **Frontend**: http://localhost:5173 (Main application)
- **Backend API**: http://localhost:8000 (API server)
- **API Docs**: http://localhost:8000/docs (Swagger UI)

## Using the Application

1. **Home Page**: Read about the platform
2. **Sign Up**: Enter your name and email (it's just mock auth)
3. **Dashboard**: Choose a subject (Algebra, Trigonometry, or Calculus)
4. **Study**: 
   - Read the lesson content
   - Solve practice problems
   - Check answers or submit your response
   - Get detailed explanations
5. **Track Progress**: Click "Progress" in the navigation to see your analytics

## Stopping the Application

Press `Ctrl+C` in the terminal where `run-all.sh` is running.

## Troubleshooting

### Port Already in Use

If you see "port already in use" errors:

**Backend (port 8000):**
```bash
lsof -ti:8000 | xargs kill -9
```

**Frontend (port 5173):**
```bash
lsof -ti:5173 | xargs kill -9
```

### Python Issues

Make sure you have Python 3.8+:
```bash
python3 --version
```

### Node Issues

Make sure you have Node.js 16+:
```bash
node --version
```

## Alternative: Run Separately

If you prefer to run backend and frontend in separate terminals:

**Terminal 1:**
```bash
./run-backend.sh
```

**Terminal 2:**
```bash
./run-frontend.sh
```

## Development Mode

Both servers run in development mode with:
- **Backend**: Auto-reload on code changes
- **Frontend**: Hot module replacement (HMR)

## Data Storage

All data is stored in your browser's localStorage:
- User profile (name, email)
- Progress data (problems solved, scores)

No server-side database is used.

## Need Help?

Check the full README.md for detailed information about:
- Project structure
- API endpoints
- Contributing guidelines
- Feature details

