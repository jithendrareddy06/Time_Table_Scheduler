# Smart Classroom Scheduler

A Web-Based Smart Classroom & Timetable Scheduler System for university project (Review-1 Level).

## 📋 Project Overview

This system automates the process of creating conflict-free timetables for university classrooms. It addresses common problems in manual scheduling:

- **Faculty Clashes**: Prevents same faculty teaching multiple classes simultaneously
- **Room Conflicts**: Ensures no double-booking of rooms
- **Resource Utilization**: Optimizes room and faculty usage
- **Administrative Effort**: Reduces manual scheduling time significantly

## 🏗️ Architecture

### System Components

1. **Database Layer** (MySQL)
   - Stores all master data (departments, courses, faculty, rooms, etc.)
   - Maintains generated timetable

2. **Backend Layer** (Flask)
   - RESTful API endpoints
   - Excel data import functionality
   - Timetable generation engine

3. **Frontend Layer** (HTML/CSS/JavaScript)
   - Admin panel for data management
   - Timetable visualization
   - User-friendly interface

4. **Scheduler Engine**
   - Rule-based algorithm
   - Constraint checking
   - Conflict-free assignment

## 📂 Project Structure

```
Smart_Classroom_Scheduler/
│
├── backend/
│   ├── app.py                 # Flask application with API endpoints
│   ├── db_config.py          # Database connection configuration
│   ├── excel_importer.py      # Excel to MySQL data import
│   └── scheduler/
│       ├── __init__.py
│       └── scheduler.py      # Timetable generation logic
│
├── database/
│   └── schema.sql            # MySQL database schema
│
├── frontend/
│   ├── index.html            # Main landing page
│   ├── admin.html            # Admin panel
│   ├── style.css             # Styling
│   └── script.js             # Frontend JavaScript
│
├── data/
│   └── Smart_Classroom_Master_Data.xlsx  # Master Excel file
│
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.7+
- MySQL (via XAMPP)
- Web browser

### Step 1: Database Setup

1. Start XAMPP and ensure MySQL is running
2. Open phpMyAdmin (http://localhost/phpmyadmin)
3. Create a new database: `smart_classroom_scheduler`
4. Import the schema:
   ```bash
   mysql -u root -p smart_classroom_scheduler < database/schema.sql
   ```
   Or execute `schema.sql` directly in phpMyAdmin

### Step 2: Python Environment Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Update database credentials in `backend/db_config.py` if needed:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'database': 'smart_classroom_scheduler',
       'user': 'root',
       'password': '',  # Your MySQL password
       'port': 3306
   }
   ```

### Step 3: Prepare Excel Data

1. Create `data/Smart_Classroom_Master_Data.xlsx` with the following sheets:
   - **Departments**: Dept_ID, Dept_Name, Program_Type
   - **Batches**: Batch_ID, Dept_ID, Semester, Section, Student_Count
   - **Courses**: Course_Code, Course_Name, Dept_ID, Semester, Type, Hours_Per_Week, Is_Elective
   - **Faculty**: Faculty_ID, Faculty_Name, Dept_ID, Max_Load_Hours, Preferred_Days
   - **Faculty_Course_Map**: Faculty_ID, Course_Code, Priority
   - **Rooms**: Room_ID, Room_Type, Capacity, Dept_ID
   - **TimeSlots**: Slot_ID, Day, Start_Time, End_Time
   - **Constraints**: Constraint_Type, Value

### Step 4: Run the Application

1. Start the Flask backend:
   ```bash
   cd backend
   python app.py
   ```
   The API will be available at `http://localhost:5000`

2. Open the frontend:
   - Open `frontend/index.html` in a web browser
   - Or use a local server (e.g., `python -m http.server` in frontend directory)

## 📊 Data Flow

```
Excel File (Master Data)
    ↓
Excel Importer (excel_importer.py)
    ↓
MySQL Database
    ↓
Scheduler Engine (scheduler.py)
    ↓
Generated Timetable
    ↓
Database Storage + API Response
    ↓
Frontend Display
```

## 🔌 API Endpoints

### Data Retrieval
- `GET /departments` - List all departments
- `GET /courses?semester=X&dept_id=Y` - List courses (with optional filters)
- `GET /faculty?dept_id=X` - List faculty
- `GET /batches?semester=X&dept_id=Y` - List batches
- `GET /rooms?dept_id=X` - List rooms
- `GET /timeslots` - List all time slots
- `GET /timetable?semester=X&dept_id=Y&batch_id=Z` - Get generated timetable

### Data Management
- `POST /import` - Import data from Excel file
  ```json
  {
    "file_path": "../data/Smart_Classroom_Master_Data.xlsx"
  }
  ```

### Timetable Generation
- `POST /generate` - Generate timetable
  ```json
  {
    "semester": 3,
    "dept_id": "CSE"
  }
  ```

## 🧠 Scheduler Logic

The scheduler uses a **rule-based greedy algorithm** with the following constraints:

1. **Faculty Availability**: No faculty can teach two classes at the same time
2. **Room Availability**: No room can be double-booked
3. **Workload Limit**: Faculty total hours ≤ Max_Load_Hours
4. **Lab Requirements**: Labs require consecutive time slots
5. **Room Type Matching**: Labs need Lab rooms, Theory needs Classrooms
6. **Capacity Check**: Room capacity must accommodate batch size
7. **Department Preference**: Prefers same-department rooms when available

### Algorithm Steps

1. Load all data (batches, courses, faculty, rooms, time slots)
2. Group courses by batch (same department and semester)
3. For each course-batch pair:
   - Find available faculty (from Faculty_Course_Map)
   - Find suitable time slots
   - Find suitable rooms (matching type and capacity)
   - Assign if all constraints satisfied
4. Save generated timetable to database

## 🎯 Usage Workflow

1. **Import Data**
   - Click "Import Excel Data" in admin panel
   - Verify data import by viewing departments/courses/faculty

2. **Generate Timetable**
   - Select semester and/or department (optional)
   - Click "Generate Timetable"
   - Wait for generation to complete

3. **View Timetable**
   - Click "Load Timetable"
   - Apply filters if needed
   - View the generated schedule

## 🔍 Review-1 Features

✅ **Data Initialization**: Complete Excel import functionality  
✅ **Database Integration**: Full MySQL schema with relationships  
✅ **API Endpoints**: RESTful API for all operations  
✅ **Timetable Generation**: Working scheduler with constraint checking  
✅ **Frontend Interface**: Admin panel for data management  
✅ **Modular Code**: Clean, well-commented, explainable code  

## 🚧 Future Enhancements

- **Advanced Algorithms**: Genetic Algorithm (GA) or Particle Swarm Optimization (PSO)
- **Multi-Objective Optimization**: Balance multiple criteria (faculty preferences, room utilization, etc.)
- **Conflict Resolution**: Automatic conflict detection and resolution suggestions
- **Export Functionality**: Export timetable to Excel/PDF
- **Web UI Data Input**: Form-based data entry (in addition to Excel)
- **Real-time Updates**: WebSocket support for live updates
- **User Authentication**: Role-based access control
- **Timetable Visualization**: Calendar view, Gantt chart
- **Statistics Dashboard**: Utilization metrics, conflict reports

## 🛠️ Technology Stack

- **Backend**: Python 3.7+, Flask 2.3.3
- **Database**: MySQL 8.0+
- **Data Processing**: Pandas 2.1.1, openpyxl 3.1.2
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Database Connector**: mysql-connector-python 8.2.0

## 📝 Notes for Viva/Review

### Key Points to Explain

1. **Data Flow**: Excel → Database → Scheduler → Output
2. **Constraint Handling**: How each constraint is checked
3. **Algorithm Choice**: Why rule-based approach (explainable, review-safe)
4. **Scalability**: System can handle multiple departments/semesters
5. **Extensibility**: Easy to add new constraints or optimization algorithms

### Demo Sequence

1. Show database schema and relationships
2. Import sample Excel data
3. View imported data via API
4. Generate timetable for a specific semester
5. Display generated timetable
6. Explain constraint checking process

## 🐛 Troubleshooting

### Database Connection Issues
- Check MySQL is running in XAMPP
- Verify credentials in `db_config.py`
- Ensure database exists

### Excel Import Errors
- Verify Excel file path is correct
- Check sheet names match exactly
- Ensure required columns are present
- Check for NULL values in primary keys

### Timetable Generation Issues
- Ensure data is imported first
- Check faculty-course mappings exist
- Verify time slots are defined
- Check room capacity vs batch size

## 👨‍💻 Development

### Code Style
- Clear comments for explainability
- Modular functions (one function per sheet)
- No unnecessary complexity
- Viva-ready code structure

### Testing
- Test with sample data first
- Verify all constraints are respected
- Check for edge cases (no available rooms, overloaded faculty)

## 📄 License

This project is developed for educational purposes (University Project).

## 👥 Author

University Project - Review-1 Submission

---

**Status**: ✅ Ready for Review-1  
**Last Updated**: 2024
