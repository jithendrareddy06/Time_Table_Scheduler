# 📖 How to Run Smart Classroom Scheduler

## Prerequisites Checklist
- ✅ Python 3.7+ installed
- ✅ XAMPP installed
- ✅ MySQL running in XAMPP

---

## 🗄️ STEP 1: Database Setup (One-Time Only)

### 1.1 Start MySQL
- Open **XAMPP Control Panel**
- Click **"Start"** button next to MySQL
- Wait until it shows green/running status

### 1.2 Create Database
1. Open browser: **http://localhost/phpmyadmin**
2. Click **"New"** on left sidebar
3. Database name: `smart_classroom_scheduler`
4. Click **"Create"**

### 1.3 Import Schema
1. Click on `smart_classroom_scheduler` database (left sidebar)
2. Click **"Import"** tab (top menu)
3. Click **"Choose File"**
4. Select: `database/schema.sql` from project folder
5. Click **"Go"** button at bottom
6. Wait for "Import has been successfully finished" message

✅ **Database is ready!**

---

## 🐍 STEP 2: Install Python Dependencies (One-Time Only)

Open terminal and run:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler
pip3 install -r requirements.txt
```

Wait for installation to complete.

---

## 🚀 STEP 3: Run the Project

### 3.1 Start Backend Server

**Open Terminal 1** and run:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 app.py
```

**Expected Output:**
```
Starting Smart Classroom Scheduler API...
API will be available at http://localhost:5000
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

✅ **Backend is running!** Keep this terminal open.

### 3.2 Open Frontend

**Option A: Direct File (Easiest)**
- Navigate to: `frontend/index.html`
- Right-click → Open with → Your browser (Chrome/Firefox/Edge)

**Option B: Local Server (Recommended)**
- **Open Terminal 2** (new terminal window)
- Run:
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/frontend
python3 -m http.server 8000
```
- Open browser: **http://localhost:8000**

---

## ✅ STEP 4: Verify Everything Works

### Test Backend API
1. Open browser: **http://localhost:5000**
2. Should see JSON with API information

### Test Frontend
1. Open `frontend/index.html` or http://localhost:8000
2. Click **"Admin Panel"** tab
3. Click **"View Departments"** button
4. Should show data (or empty if no data imported yet)

---

## 📊 STEP 5: Import Sample Data (Optional)

### Create Sample Excel File
**Open Terminal 3** (new terminal):

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py
```

This creates: `data/Smart_Classroom_Master_Data.xlsx`

### Import Data via Frontend
1. In browser (frontend page)
2. Go to **"Admin Panel"** tab
3. Click **"Import Excel Data"** button
4. Wait for success message
5. Click **"View Departments"** to verify

---

## 🎯 Quick Reference

| What | Command | URL/File |
|------|---------|----------|
| **Backend** | `cd backend && python3 app.py` | http://localhost:5000 |
| **Frontend** | Open `frontend/index.html` | file:// or http://localhost:8000 |
| **Database** | phpMyAdmin | http://localhost/phpmyadmin |
| **Create Sample Data** | `cd backend && python3 create_sample_excel.py` | - |

---

## 🛑 How to Stop

### Stop Backend
- Go to Terminal 1 (where backend is running)
- Press **Ctrl + C**

### Stop Frontend Server (if using Option B)
- Go to Terminal 2 (where frontend server is running)
- Press **Ctrl + C**

### Stop MySQL
- XAMPP Control Panel → Click **"Stop"** next to MySQL

---

## ❗ Troubleshooting

### "Database connection failed"
- ✅ Check MySQL is running in XAMPP
- ✅ Verify database `smart_classroom_scheduler` exists
- ✅ Check `backend/db_config.py` - password should be empty for default XAMPP

### "Port 5000 already in use"
```bash
# Find and kill process
lsof -ti:5000 | xargs kill -9
# Then run backend again
```

### "Cannot connect to API" in frontend
- ✅ Make sure backend is running (Terminal 1)
- ✅ Check http://localhost:5000 works in browser
- ✅ Try http://127.0.0.1:5000 instead

### "Module not found" errors
```bash
# Reinstall dependencies
pip3 install -r requirements.txt
```

---

## 📝 Summary

**Minimum commands to run:**

1. **Terminal 1:**
   ```bash
   cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
   python3 app.py
   ```

2. **Browser:**
   - Open `frontend/index.html`

**That's it!** 🎉

---

## 🎬 Demo Flow for Review

1. Show database in phpMyAdmin
2. Import Excel data (via frontend)
3. View imported data (departments, courses, faculty)
4. Generate timetable (semester 3)
5. Display generated timetable
6. Explain scheduler logic

---

**Need Help?** Check `README.md` for detailed documentation.
