#!/bin/bash

# Smart Classroom Scheduler - Start Script
# This script starts the Flask backend server

echo "🚀 Starting Smart Classroom Scheduler..."
echo ""
echo "📋 Make sure:"
echo "   1. MySQL is running (XAMPP or system MySQL)"
echo "   2. Database 'Jithu' exists"
echo "   3. Schema is imported (if first time)"
echo ""
echo "Starting Flask backend on http://localhost:5000"
echo "Press Ctrl+C to stop"
echo ""
echo "----------------------------------------"
echo ""

cd "$(dirname "$0")/backend"
python3 app.py
