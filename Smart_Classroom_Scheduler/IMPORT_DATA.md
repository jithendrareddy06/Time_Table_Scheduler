# 📊 How to Import Data into Database

## Method 1: Using Frontend (Easiest) ⭐

### Step 1: Create Sample Excel File (if you don't have one)
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py
```

This creates: `data/Smart_Classroom_Master_Data.xlsx`

### Step 2: Start Backend
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 app.py
```

### Step 3: Import via Frontend
1. Open `frontend/index.html` in browser
2. Click **"Admin Panel"** tab
3. Click **"Import Excel Data"** button
4. Wait for success message
5. Done! ✅

---

## Method 2: Using Python Script (Direct)

### Step 1: Make sure you have Excel file
Place your Excel file at: `data/Smart_Classroom_Master_Data.xlsx`

### Step 2: Run Import Script
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 excel_importer.py
```

This will import all sheets from Excel to database.

---

## Method 3: Manual Import via phpMyAdmin

### Step 1: Open phpMyAdmin
http://localhost/phpmyadmin

### Step 2: Select Database
Click on `smart_classroom_scheduler` in left sidebar

### Step 3: Import Each Table
For each table (Departments, Batches, Courses, etc.):
1. Click on table name
2. Click **"Import"** tab
3. Choose CSV/Excel file
4. Click **"Go"**

---

## ✅ Verify Data is Imported

### Option A: Via Frontend
1. Open `frontend/index.html`
2. Click **"Admin Panel"**
3. Click **"View Departments"** (or any other view button)
4. Should show your data

### Option B: Via phpMyAdmin
1. Open phpMyAdmin
2. Select `smart_classroom_scheduler` database
3. Click on any table (e.g., `Departments`)
4. Click **"Browse"** tab
5. Should see your data

### Option C: Via API
Open browser: http://localhost:5000/departments
Should show JSON with your data

---

## 📋 Excel File Requirements

Your Excel file must have these sheets with exact names:

1. **Departments** - Columns: Dept_ID, Dept_Name, Program_Type
2. **Batches** - Columns: Batch_ID, Dept_ID, Semester, Section, Student_Count
3. **Courses** - Columns: Course_Code, Course_Name, Dept_ID, Semester, Type, Hours_Per_Week, Is_Elective
4. **Faculty** - Columns: Faculty_ID, Faculty_Name, Dept_ID, Max_Load_Hours, Preferred_Days
5. **Faculty_Course_Map** - Columns: Faculty_ID, Course_Code, Priority
6. **Rooms** - Columns: Room_ID, Room_Type, Capacity, Dept_ID
7. **TimeSlots** - Columns: Slot_ID, Day, Start_Time, End_Time
8. **Constraints** - Columns: Constraint_Type, Value

---

## 🐛 Troubleshooting

### "Excel file not found"
- Make sure file is at: `data/Smart_Classroom_Master_Data.xlsx`
- Check file name is exactly: `Smart_Classroom_Master_Data.xlsx`

### "Sheet not found"
- Check sheet names match exactly (case-sensitive)
- Required sheets: Departments, Batches, Courses, Faculty, Faculty_Course_Map, Rooms, TimeSlots, Constraints

### "NULL primary key error"
- Make sure all primary key columns have values
- No empty cells in: Dept_ID, Batch_ID, Course_Code, Faculty_ID, Room_ID, Slot_ID

### "Database connection failed"
- Check MySQL is running in XAMPP
- Verify database name: `smart_classroom_scheduler`
- Check password in `backend/db_config.py`

---

## 🎯 Quick Start (All Steps)

```bash
# 1. Create sample Excel file
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py

# 2. Start backend
python3 app.py

# 3. In browser: Open frontend/index.html
# 4. Click "Admin Panel" → "Import Excel Data"
```

Done! ✅
