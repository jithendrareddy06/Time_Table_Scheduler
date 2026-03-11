#!/bin/bash

# Smart Classroom Scheduler - Run Script

echo "🚀 Starting Smart Classroom Scheduler..."
echo ""

# Check if MySQL is running (optional check)
echo "📋 Make sure MySQL is running in XAMPP"
echo ""

# Start Flask backend
echo "🔧 Starting Flask backend server..."
cd backend
python3 app.py
