#!/bin/bash

echo "Starting Math Lessons Frontend..."
echo "================================"

# Navigate to frontend directory
cd frontend

# Check if node_modules exists, if not install dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi

# Start the Vite dev server
echo "Starting Vite dev server on http://localhost:5173"
echo "================================"
npm run dev

