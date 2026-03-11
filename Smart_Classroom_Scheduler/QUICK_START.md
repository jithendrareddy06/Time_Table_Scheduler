# 🚀 Quick Start Commands

## Step 1: Start MySQL (XAMPP)
- Open XAMPP Control Panel
- Click "Start" next to MySQL

## Step 2: Create Database (One-time setup)
Open phpMyAdmin: http://localhost/phpmyadmin

Then run this SQL:
```sql
CREATE DATABASE smart_classroom_scheduler;
```

Then import schema:
- Select `smart_classroom_scheduler` database
- Click "Import" tab
- Choose file: `database/schema.sql`
- Click "Go"

## Step 3: Start Backend Server

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 app.py
```

**Keep this terminal open!** The server will run here.

## Step 4: Open Frontend

**Option A: Direct file (Easiest)**
```bash
# Just open this file in your browser:
frontend/index.html
```

**Option B: Local server (Recommended)**
Open a NEW terminal and run:
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/frontend
python3 -m http.server 8000
```

Then open browser: http://localhost:8000

---

## 🎯 All-in-One Commands (Copy-Paste)

### Terminal 1 - Backend:
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend && python3 app.py
```

### Terminal 2 - Frontend (Optional):
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/frontend && python3 -m http.server 8000
```

---

## ✅ Verify It's Working

1. Backend: Open http://localhost:5000 in browser → Should show API info
2. Frontend: Open `frontend/index.html` → Should show the interface

---

## 📝 First Time Setup (Optional - Create Sample Data)

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py
```

This creates sample Excel file for testing.
