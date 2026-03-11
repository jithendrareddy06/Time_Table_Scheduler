# 📅 Where is the Timetable Stored?

## Database Storage Location

The generated timetable is stored in the **`Timetable`** table in your MySQL database **`Jithu`**.

### Table Structure:
- **Table Name:** `Timetable`
- **Database:** `Jithu`
- **Location:** MySQL database on localhost

### Columns in Timetable Table:
- `Timetable_ID` - Auto-increment primary key
- `Batch_ID` - Which batch/class
- `Course_Code` - Which course
- `Faculty_ID` - Which faculty member
- `Room_ID` - Which room
- `Slot_ID` - Which time slot
- `Day` - Day of week
- `Semester` - Semester number

---

## How to View Timetable

### Method 1: Via Frontend (Easiest) ⭐

1. Open frontend: http://localhost:8000
2. Click **"Admin Panel"** tab
3. Click **"Load Timetable"** button
4. Timetable will be displayed in a table format

### Method 2: Via API

Open in browser:
```
http://localhost:5000/timetable
```

Or with filters:
```
http://localhost:5000/timetable?semester=3
http://localhost:5000/timetable?dept_id=CSE
http://localhost:5000/timetable?batch_id=CSE-3-A
```

### Method 3: Via phpMyAdmin

1. Open: http://localhost/phpmyadmin
2. Select database: **Jithu**
3. Click on **`Timetable`** table
4. Click **"Browse"** tab
5. View all timetable entries

### Method 4: Via MySQL Terminal

```sql
USE Jithu;
SELECT * FROM Timetable;
```

Or with details:
```sql
SELECT 
    t.Day,
    ts.Start_Time,
    ts.End_Time,
    b.Batch_ID,
    b.Section,
    c.Course_Code,
    c.Course_Name,
    f.Faculty_Name,
    r.Room_ID,
    r.Room_Type
FROM Timetable t
JOIN Batches b ON t.Batch_ID = b.Batch_ID
JOIN Courses c ON t.Course_Code = c.Course_Code
JOIN Faculty f ON t.Faculty_ID = f.Faculty_ID
JOIN Rooms r ON t.Room_ID = r.Room_ID
JOIN TimeSlots ts ON t.Slot_ID = ts.Slot_ID
ORDER BY t.Day, ts.Start_Time;
```

### Method 5: Via Python Script

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 -c "
from db_config import get_db_connection
conn = get_db_connection()
cursor = conn.cursor(dictionary=True)

cursor.execute('''
    SELECT 
        t.Day,
        ts.Start_Time,
        ts.End_Time,
        b.Batch_ID,
        b.Section,
        c.Course_Code,
        c.Course_Name,
        f.Faculty_Name,
        r.Room_ID,
        r.Room_Type
    FROM Timetable t
    JOIN Batches b ON t.Batch_ID = b.Batch_ID
    JOIN Courses c ON t.Course_Code = c.Course_Code
    JOIN Faculty f ON t.Faculty_ID = f.Faculty_ID
    JOIN Rooms r ON t.Room_ID = r.Room_ID
    JOIN TimeSlots ts ON t.Slot_ID = ts.Slot_ID
    ORDER BY t.Day, ts.Start_Time
''')

entries = cursor.fetchall()
print(f'Total timetable entries: {len(entries)}')
for entry in entries[:10]:  # Show first 10
    print(entry)

cursor.close()
conn.close()
"
```

---

## How to Generate Timetable

### Step 1: Make sure you have data
- Departments ✓
- Batches ✓
- Courses ✓
- Faculty ✓
- Faculty_Course_Map ✓
- Rooms ✓
- TimeSlots ✓

### Step 2: Generate via Frontend
1. Go to **"Admin Panel"**
2. Enter Semester (optional): e.g., `3`
3. Enter Department ID (optional): e.g., `CSE`
4. Click **"Generate Timetable"** button
5. Wait for success message
6. Click **"Load Timetable"** to view

### Step 3: Generate via API
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"semester": 3, "dept_id": "CSE"}'
```

---

## Check Timetable Status

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 -c "
from db_config import get_db_connection
conn = get_db_connection()
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) FROM Timetable')
count = cursor.fetchone()[0]
print(f'📊 Timetable entries: {count}')
cursor.close()
conn.close()
"
```

---

## Summary

**Storage Location:**
- **Database:** `Jithu`
- **Table:** `Timetable`
- **Access:** Via frontend, API, phpMyAdmin, or MySQL terminal

**To View:**
1. Frontend: Click "Load Timetable" button
2. API: http://localhost:5000/timetable
3. phpMyAdmin: Browse `Timetable` table
4. MySQL: `SELECT * FROM Timetable;`

**To Generate:**
1. Frontend: Click "Generate Timetable" button
2. API: POST to `/generate` endpoint
