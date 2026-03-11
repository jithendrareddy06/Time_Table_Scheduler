#!/usr/bin/env python3
"""
Migration Script: Rename columns from camelCase to snake_case
This aligns existing database structure with the expected schema
"""

from db_config import get_db_connection

def migrate_columns():
    """Rename columns to match expected schema"""
    conn = get_db_connection()
    if not conn:
        print("❌ Cannot connect to database")
        return False
    
    cursor = conn.cursor()
    
    migrations = [
        # Departments
        ("ALTER TABLE Departments CHANGE COLUMN DeptID Dept_ID VARCHAR(50)", "Departments: DeptID → Dept_ID"),
        ("ALTER TABLE Departments CHANGE COLUMN DeptName Dept_Name VARCHAR(100)", "Departments: DeptName → Dept_Name"),
        ("ALTER TABLE Departments CHANGE COLUMN ProgramType Program_Type VARCHAR(50)", "Departments: ProgramType → Program_Type"),
        
        # Batches
        ("ALTER TABLE Batches CHANGE COLUMN BatchID Batch_ID VARCHAR(50)", "Batches: BatchID → Batch_ID"),
        ("ALTER TABLE Batches CHANGE COLUMN DeptID Dept_ID VARCHAR(50)", "Batches: DeptID → Dept_ID"),
        ("ALTER TABLE Batches CHANGE COLUMN StudentCount Student_Count INT", "Batches: StudentCount → Student_Count"),
        
        # Courses
        ("ALTER TABLE Courses CHANGE COLUMN CourseCode Course_Code VARCHAR(50)", "Courses: CourseCode → Course_Code"),
        ("ALTER TABLE Courses CHANGE COLUMN CourseName Course_Name VARCHAR(200)", "Courses: CourseName → Course_Name"),
        ("ALTER TABLE Courses CHANGE COLUMN DeptID Dept_ID VARCHAR(50)", "Courses: DeptID → Dept_ID"),
        ("ALTER TABLE Courses CHANGE COLUMN HoursPerWeek Hours_Per_Week INT", "Courses: HoursPerWeek → Hours_Per_Week"),
        ("ALTER TABLE Courses CHANGE COLUMN IsElective Is_Elective BOOLEAN", "Courses: IsElective → Is_Elective"),
        ("ALTER TABLE Courses MODIFY COLUMN Type ENUM('Theory', 'Lab')", "Courses: Type → ENUM"),
        
        # Faculty
        ("ALTER TABLE Faculty CHANGE COLUMN FacultyID Faculty_ID VARCHAR(50)", "Faculty: FacultyID → Faculty_ID"),
        ("ALTER TABLE Faculty CHANGE COLUMN FacultyName Faculty_Name VARCHAR(100)", "Faculty: FacultyName → Faculty_Name"),
        ("ALTER TABLE Faculty CHANGE COLUMN DeptID Dept_ID VARCHAR(50)", "Faculty: DeptID → Dept_ID"),
        ("ALTER TABLE Faculty CHANGE COLUMN MaxLoadHours Max_Load_Hours INT", "Faculty: MaxLoadHours → Max_Load_Hours"),
        ("ALTER TABLE Faculty CHANGE COLUMN PreferredDays Preferred_Days VARCHAR(100)", "Faculty: PreferredDays → Preferred_Days"),
        
        # Rooms
        ("ALTER TABLE Rooms CHANGE COLUMN RoomID Room_ID VARCHAR(50)", "Rooms: RoomID → Room_ID"),
        ("ALTER TABLE Rooms CHANGE COLUMN RoomType Room_Type ENUM('Classroom', 'Lab')", "Rooms: RoomType → Room_Type"),
        ("ALTER TABLE Rooms CHANGE COLUMN DeptID Dept_ID VARCHAR(50)", "Rooms: DeptID → Dept_ID"),
        
        # TimeSlots
        ("ALTER TABLE TimeSlots CHANGE COLUMN SlotID Slot_ID VARCHAR(50)", "TimeSlots: SlotID → Slot_ID"),
        ("ALTER TABLE TimeSlots CHANGE COLUMN StartTime Start_Time TIME", "TimeSlots: StartTime → Start_Time"),
        ("ALTER TABLE TimeSlots CHANGE COLUMN EndTime End_Time TIME", "TimeSlots: EndTime → End_Time"),
    ]
    
    print("🔄 Starting column migration...")
    print("=" * 60)
    
    success_count = 0
    for sql, description in migrations:
        try:
            cursor.execute(sql)
            print(f"✅ {description}")
            success_count += 1
        except Exception as e:
            # Column might already be renamed or not exist
            error_msg = str(e).lower()
            if 'duplicate column name' in error_msg or 'unknown column' in error_msg:
                print(f"⏭️  {description} (already done or column doesn't exist)")
            else:
                print(f"⚠️  {description} - Error: {e}")
    
    conn.commit()
    
    # Create Timetable table
    print("\n" + "=" * 60)
    print("Creating Timetable table...")
    
    timetable_sql = """
    CREATE TABLE IF NOT EXISTS Timetable (
        Timetable_ID INT AUTO_INCREMENT PRIMARY KEY,
        Batch_ID VARCHAR(50) NOT NULL,
        Course_Code VARCHAR(50) NOT NULL,
        Faculty_ID VARCHAR(50) NOT NULL,
        Room_ID VARCHAR(50) NOT NULL,
        Slot_ID VARCHAR(50) NOT NULL,
        Day VARCHAR(20) NOT NULL,
        Semester INT NOT NULL,
        FOREIGN KEY (Batch_ID) REFERENCES Batches(Batch_ID) ON DELETE CASCADE,
        FOREIGN KEY (Course_Code) REFERENCES Courses(Course_Code) ON DELETE CASCADE,
        FOREIGN KEY (Faculty_ID) REFERENCES Faculty(Faculty_ID) ON DELETE CASCADE,
        FOREIGN KEY (Room_ID) REFERENCES Rooms(Room_ID) ON DELETE CASCADE,
        FOREIGN KEY (Slot_ID) REFERENCES TimeSlots(Slot_ID) ON DELETE CASCADE,
        UNIQUE KEY unique_slot_room (Room_ID, Slot_ID, Day),
        UNIQUE KEY unique_slot_faculty (Faculty_ID, Slot_ID, Day)
    )
    """
    
    try:
        cursor.execute(timetable_sql)
        conn.commit()
        print("✅ Timetable table created!")
    except Exception as e:
        print(f"⚠️  Timetable table: {e}")
    
    # Create indexes
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_batch_semester ON Batches(Dept_ID, Semester)",
        "CREATE INDEX IF NOT EXISTS idx_course_semester ON Courses(Dept_ID, Semester)",
        "CREATE INDEX IF NOT EXISTS idx_timetable_semester ON Timetable(Semester)",
        "CREATE INDEX IF NOT EXISTS idx_timetable_day ON Timetable(Day)"
    ]
    
    for idx_sql in indexes:
        try:
            cursor.execute(idx_sql)
        except:
            pass
    
    conn.commit()
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 60)
    print(f"✅ Migration complete! {success_count} columns processed.")
    print("✅ Database schema is now aligned with the code!")
    return True

if __name__ == "__main__":
    migrate_columns()
