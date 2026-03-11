# 🚀 How to Run Smart Classroom Scheduler

## Quick Start (3 Steps)

### Step 1: Start Backend Server

Open **Terminal 1** and run:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 app.py
```

**Expected Output:**
```
Starting Smart Classroom Scheduler API...
API will be available at http://localhost:5000
 * Running on http://0.0.0.0:5000
```

✅ **Keep this terminal open!** The backend must keep running.

---

### Step 2: Start Frontend Server

Open **Terminal 2** (new terminal) and run:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/frontend
python3 -m http.server 8000
```

**Expected Output:**
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```

✅ **Keep this terminal open too!**

---

### Step 3: Open in Browser

Open your web browser and go to:

**http://localhost:8000**

Or:

**http://127.0.0.1:8000**

---

## ✅ Verify Everything is Running

### Check Backend:
Open in browser: **http://localhost:5000**

Should show JSON with API endpoints.

### Check Frontend:
Open in browser: **http://localhost:8000**

Should show the Smart Classroom Scheduler interface.

---

## 📋 Complete Setup (First Time Only)

### 1. Database Setup

Make sure MySQL is running and database exists:

```sql
-- In MySQL terminal or phpMyAdmin
USE Jithu;
SHOW TABLES;
```

Should show: Departments, Batches, Courses, Faculty, Rooms, TimeSlots, Timetable, etc.

### 2. Import Sample Data (Optional)

If you don't have data yet:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py
python3 import_data.py
```

---

## 🎯 Usage Workflow

1. **Start Backend** (Terminal 1)
2. **Start Frontend** (Terminal 2)
3. **Open Browser**: http://localhost:8000
4. **Import Data**: Click "Admin Panel" → "Import Excel Data"
5. **Generate Timetable**: Click "Generate Timetable"
6. **View Timetable**: Click "📅 Timetable" tab

---

## 🛑 How to Stop

### Stop Backend:
- Go to Terminal 1
- Press **Ctrl + C**

### Stop Frontend:
- Go to Terminal 2
- Press **Ctrl + C**

---

## 📝 All Commands Summary

**Terminal 1 (Backend):**
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 app.py
```

**Terminal 2 (Frontend):**
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/frontend
python3 -m http.server 8000
```

**Browser:**
```
http://localhost:8000
```

---

## ❗ Troubleshooting

### "Port 5000 already in use"
```bash
lsof -ti:5000 | xargs kill -9
```

### "Port 8000 already in use"
```bash
lsof -ti:8000 | xargs kill -9
```

### "Database connection failed"
- Check MySQL is running
- Verify database "Jithu" exists
- Check password in `backend/db_config.py`

### "Cannot connect to API"
- Make sure backend is running (Terminal 1)
- Check http://localhost:5000 works

---

## 🎬 Quick Demo Flow

1. ✅ Start backend → `python3 app.py`
2. ✅ Start frontend → `python3 -m http.server 8000`
3. ✅ Open browser → http://localhost:8000
4. ✅ Click "Admin Panel"
5. ✅ Click "View Departments" (verify data)
6. ✅ Click "Generate Timetable"
7. ✅ Click "📅 Timetable" tab (view result)

---

**That's it! You're ready to go! 🎉**
