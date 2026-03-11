# Quick Setup Guide

## Prerequisites Check

- [ ] Python 3.7+ installed
- [ ] XAMPP installed and MySQL running
- [ ] Web browser (Chrome/Firefox/Edge)

## Step-by-Step Setup

### 1. Database Setup (5 minutes)

1. Start XAMPP Control Panel
2. Start MySQL service
3. Open phpMyAdmin: http://localhost/phpmyadmin
4. Create database:
   ```sql
   CREATE DATABASE smart_classroom_scheduler;
   ```
5. Import schema:
   - Click on `smart_classroom_scheduler` database
   - Go to "Import" tab
   - Choose file: `database/schema.sql`
   - Click "Go"

### 2. Python Setup (2 minutes)

```bash
# Install dependencies
pip install -r requirements.txt

# Or if using pip3
pip3 install -r requirements.txt
```

### 3. Database Configuration (1 minute)

Edit `backend/db_config.py` if your MySQL password is not empty:

```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'smart_classroom_scheduler',
    'user': 'root',
    'password': 'your_password_here',  # Change if needed
    'port': 3306
}
```

### 4. Create Sample Data (Optional - 1 minute)

```bash
cd backend
python create_sample_excel.py
```

This creates a sample Excel file at `data/Smart_Classroom_Master_Data.xlsx`

### 5. Start Backend Server (1 minute)

```bash
cd backend
python app.py
```

You should see:
```
Starting Smart Classroom Scheduler API...
API will be available at http://localhost:5000
 * Running on http://0.0.0.0:5000
```

### 6. Open Frontend (1 minute)

**Option A: Direct File**
- Open `frontend/index.html` in your web browser

**Option B: Local Server (Recommended)**
```bash
cd frontend
python -m http.server 8000
# Then open http://localhost:8000 in browser
```

## Testing the System

### Test 1: Import Data
1. Go to Admin Panel
2. Click "Import Excel Data"
3. Wait for success message
4. Click "View Departments" to verify

### Test 2: View Data
1. Click "View Courses"
2. Click "View Faculty"
3. Verify data is displayed

### Test 3: Generate Timetable
1. Enter Semester: `3` (optional)
2. Click "Generate Timetable"
3. Wait for success message
4. Click "Load Timetable"
5. Verify timetable is displayed

## Troubleshooting

### "Cannot connect to backend API"
- Make sure Flask server is running (`python app.py` in backend folder)
- Check if port 5000 is available
- Try `http://127.0.0.1:5000` instead of `localhost:5000`

### "Database connection failed"
- Check MySQL is running in XAMPP
- Verify database name is `smart_classroom_scheduler`
- Check password in `db_config.py`
- Try creating database manually in phpMyAdmin

### "Excel file not found"
- Make sure `Smart_Classroom_Master_Data.xlsx` exists in `data/` folder
- Run `create_sample_excel.py` to create sample file
- Check file path in import function

### Import Errors
- Verify Excel file has all required sheets
- Check sheet names match exactly (case-sensitive)
- Ensure no NULL values in primary key columns
- Check data types match schema

## Next Steps

1. Replace sample Excel with your actual data
2. Customize constraints in scheduler
3. Test with different semesters/departments
4. Prepare for Review-1 presentation

## For Review-1 Demo

**Recommended Demo Flow:**
1. Show project structure
2. Show database schema (phpMyAdmin)
3. Import Excel data (via frontend)
4. View imported data
5. Generate timetable
6. Display generated timetable
7. Explain scheduler logic

**Key Points to Mention:**
- Data initialization from Excel ✓
- Database integration ✓
- API endpoints working ✓
- Timetable generation functional ✓
- Future scope: GA/PSO algorithms
- System supports multiple departments/semesters

---

**Total Setup Time: ~10 minutes**
