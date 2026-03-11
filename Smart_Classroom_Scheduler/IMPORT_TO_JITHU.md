# 📊 Import Schema to Jithu Database

## ✅ Step 1: Database Configuration Updated
Your `db_config.py` is now set to use database: **Jithu**

---

## 🗄️ Step 2: Import Schema (Choose One Method)

### Method A: Using MySQL Terminal (Easiest) ⭐

In your MySQL terminal (where you created the database):

```sql
use Jithu;
source /home/sjithu/Desktop/Smart_Classroom_Scheduler/database/schema.sql;
```

Or if you're in a different location:

```sql
use Jithu;
source database/schema.sql;
```

**Note:** Make sure you're in the project root directory when using relative path.

---

### Method B: Copy-Paste SQL Commands

1. Open the schema file:
   ```bash
   cat /home/sjithu/Desktop/Smart_Classroom_Scheduler/database/schema.sql
   ```

2. Copy all the SQL commands

3. In MySQL terminal:
   ```sql
   use Jithu;
   ```
   Then paste all the SQL commands and press Enter

---

### Method C: Using Python Script

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 -c "from db_config import execute_sql_file; execute_sql_file('../database/schema.sql')"
```

---

### Method D: Using phpMyAdmin

1. Open: http://localhost/phpmyadmin
2. Select database: **Jithu** (left sidebar)
3. Click **"Import"** tab
4. Choose file: `database/schema.sql`
5. Click **"Go"**

---

## ✅ Step 3: Verify Schema is Imported

In MySQL terminal:

```sql
use Jithu;
show tables;
```

You should see these tables:
- Departments
- Batches
- Courses
- Faculty
- Faculty_Course_Map
- Rooms
- TimeSlots
- Constraints
- Timetable

---

## 📊 Step 4: Import Data

### Option 1: Create Sample Data and Import

```bash
# Create sample Excel file
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py

# Import data to database
python3 import_data.py
```

### Option 2: Import via Frontend

1. Start backend:
   ```bash
   cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
   python3 app.py
   ```

2. Open `frontend/index.html` in browser

3. Click **"Admin Panel"** → **"Import Excel Data"**

---

## ✅ Step 5: Verify Data is Stored

In MySQL terminal:

```sql
use Jithu;
SELECT * FROM Departments;
SELECT * FROM Courses;
SELECT * FROM Faculty;
```

Or use frontend: Click "View Departments" etc.

---

## 🎯 Quick Summary

**In MySQL Terminal:**
```sql
use Jithu;
source /home/sjithu/Desktop/Smart_Classroom_Scheduler/database/schema.sql;
```

**Then in Terminal:**
```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 create_sample_excel.py
python3 import_data.py
```

Done! ✅
