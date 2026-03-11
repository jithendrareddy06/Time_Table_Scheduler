"""
Excel Importer Module
Reads data from Excel file and imports into MySQL database
"""

import pandas as pd
from db_config import get_db_connection
import os


def validate_data(df, required_columns, primary_key_column):
    """
    Validate Excel data before insertion
    
    Args:
        df (DataFrame): DataFrame to validate
        required_columns (list): List of required column names
        primary_key_column (str): Primary key column name
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Check if required columns exist
    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        print(f"Missing columns: {missing_columns}")
        return False
    
    # Check for NULL primary keys
    if primary_key_column in df.columns:
        null_keys = df[primary_key_column].isna().sum()
        if null_keys > 0:
            print(f"Found {null_keys} NULL values in primary key column: {primary_key_column}")
            return False
    
    return True


def import_departments(excel_path):
    """
    Import Departments sheet from Excel to database
    
    Args:
        excel_path (str): Path to Excel file
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Departments')
        
        # Validate data
        required_columns = ['Dept_ID', 'Dept_Name', 'Program_Type']
        if not validate_data(df, required_columns, 'Dept_ID'):
            print("Departments data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        # cursor.execute("DELETE FROM Departments")
        
        # Insert data
        insert_query = """
            INSERT INTO Departments (Dept_ID, Dept_Name, Program_Type)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Dept_Name = VALUES(Dept_Name),
                Program_Type = VALUES(Program_Type)
        """
        
        for _, row in df.iterrows():
            cursor.execute(insert_query, (
                str(row['Dept_ID']),
                str(row['Dept_Name']),
                str(row['Program_Type']) if pd.notna(row['Program_Type']) else None
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} departments")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing departments: {e}")
        return False


def import_batches(excel_path):
    """
    Import Batches sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Batches')
        
        required_columns = ['Batch_ID', 'Dept_ID', 'Semester', 'Section', 'Student_Count']
        if not validate_data(df, required_columns, 'Batch_ID'):
            print("Batches data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        insert_query = """
            INSERT INTO Batches (Batch_ID, Dept_ID, Semester, Section, Student_Count)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Dept_ID = VALUES(Dept_ID),
                Semester = VALUES(Semester),
                Section = VALUES(Section),
                Student_Count = VALUES(Student_Count)
        """
        
        for _, row in df.iterrows():
            cursor.execute(insert_query, (
                str(row['Batch_ID']),
                str(row['Dept_ID']),
                int(row['Semester']),
                str(row['Section']),
                int(row['Student_Count']) if pd.notna(row['Student_Count']) else 0
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} batches")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing batches: {e}")
        return False


def import_courses(excel_path):
    """
    Import Courses sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Courses')
        
        required_columns = ['Course_Code', 'Course_Name', 'Dept_ID', 'Semester', 'Type', 'Hours_Per_Week', 'Is_Elective']
        if not validate_data(df, required_columns, 'Course_Code'):
            print("Courses data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        insert_query = """
            INSERT INTO Courses (Course_Code, Course_Name, Dept_ID, Semester, Type, Hours_Per_Week, Is_Elective)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Course_Name = VALUES(Course_Name),
                Dept_ID = VALUES(Dept_ID),
                Semester = VALUES(Semester),
                Type = VALUES(Type),
                Hours_Per_Week = VALUES(Hours_Per_Week),
                Is_Elective = VALUES(Is_Elective)
        """
        
        for _, row in df.iterrows():
            is_elective = bool(row['Is_Elective']) if pd.notna(row['Is_Elective']) else False
            cursor.execute(insert_query, (
                str(row['Course_Code']),
                str(row['Course_Name']),
                str(row['Dept_ID']),
                int(row['Semester']),
                str(row['Type']),
                int(row['Hours_Per_Week']),
                is_elective
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} courses")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing courses: {e}")
        return False


def import_faculty(excel_path):
    """
    Import Faculty sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Faculty')
        
        required_columns = ['Faculty_ID', 'Faculty_Name', 'Dept_ID', 'Max_Load_Hours', 'Preferred_Days']
        if not validate_data(df, required_columns, 'Faculty_ID'):
            print("Faculty data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        insert_query = """
            INSERT INTO Faculty (Faculty_ID, Faculty_Name, Dept_ID, Max_Load_Hours, Preferred_Days)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Faculty_Name = VALUES(Faculty_Name),
                Dept_ID = VALUES(Dept_ID),
                Max_Load_Hours = VALUES(Max_Load_Hours),
                Preferred_Days = VALUES(Preferred_Days)
        """
        
        for _, row in df.iterrows():
            cursor.execute(insert_query, (
                str(row['Faculty_ID']),
                str(row['Faculty_Name']),
                str(row['Dept_ID']),
                int(row['Max_Load_Hours']) if pd.notna(row['Max_Load_Hours']) else 20,
                str(row['Preferred_Days']) if pd.notna(row['Preferred_Days']) else None
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} faculty members")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing faculty: {e}")
        return False


def import_faculty_course_map(excel_path):
    """
    Import Faculty_Course_Map sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Faculty_Course_Map')
        
        required_columns = ['Faculty_ID', 'Course_Code', 'Priority']
        if not validate_data(df, required_columns, None):
            print("Faculty_Course_Map data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        # Check which column names exist in the table
        cursor.execute("SHOW COLUMNS FROM Faculty_Course_Map")
        columns = [col[0] for col in cursor.fetchall()]
        
        # Use appropriate column names based on what exists in table
        if 'Faculty_ID' in columns and 'Course_Code' in columns:
            insert_query = """
                INSERT INTO Faculty_Course_Map (Faculty_ID, Course_Code, Priority)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    Priority = VALUES(Priority)
            """
            faculty_col = 'Faculty_ID'
            course_col = 'Course_Code'
        else:
            # Use old column names
            insert_query = """
                INSERT INTO Faculty_Course_Map (FacultyID, CourseCode, Priority)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    Priority = VALUES(Priority)
            """
            faculty_col = 'FacultyID'
            course_col = 'CourseCode'
        
        for _, row in df.iterrows():
            priority = int(row['Priority']) if pd.notna(row['Priority']) else 1
            # Handle both column name formats from Excel
            faculty_id = str(row.get('Faculty_ID') or row.get('FacultyID', ''))
            course_code = str(row.get('Course_Code') or row.get('CourseCode', ''))
            cursor.execute(insert_query, (faculty_id, course_code, priority))
        
        connection.commit()
        print(f"Successfully imported {len(df)} faculty-course mappings")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing faculty-course map: {e}")
        return False


def import_rooms(excel_path):
    """
    Import Rooms sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Rooms')
        
        required_columns = ['Room_ID', 'Room_Type', 'Capacity', 'Dept_ID']
        if not validate_data(df, required_columns, 'Room_ID'):
            print("Rooms data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        insert_query = """
            INSERT INTO Rooms (Room_ID, Room_Type, Capacity, Dept_ID)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Room_Type = VALUES(Room_Type),
                Capacity = VALUES(Capacity),
                Dept_ID = VALUES(Dept_ID)
        """
        
        for _, row in df.iterrows():
            cursor.execute(insert_query, (
                str(row['Room_ID']),
                str(row['Room_Type']),
                int(row['Capacity']),
                str(row['Dept_ID']) if pd.notna(row['Dept_ID']) else None
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} rooms")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing rooms: {e}")
        return False


def import_timeslots(excel_path):
    """
    Import TimeSlots sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='TimeSlots')
        
        required_columns = ['Slot_ID', 'Day', 'Start_Time', 'End_Time']
        if not validate_data(df, required_columns, 'Slot_ID'):
            print("TimeSlots data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        insert_query = """
            INSERT INTO TimeSlots (Slot_ID, Day, Start_Time, End_Time)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                Day = VALUES(Day),
                Start_Time = VALUES(Start_Time),
                End_Time = VALUES(End_Time)
        """
        
        for _, row in df.iterrows():
            cursor.execute(insert_query, (
                str(row['Slot_ID']),
                str(row['Day']),
                str(row['Start_Time']),
                str(row['End_Time'])
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} time slots")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing time slots: {e}")
        return False


def import_constraints(excel_path):
    """
    Import Constraints sheet from Excel to database
    """
    try:
        df = pd.read_excel(excel_path, sheet_name='Constraints')
        
        required_columns = ['Constraint_Type', 'Value']
        if not validate_data(df, required_columns, None):
            print("Constraints data validation failed")
            return False
        
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        # Clear existing constraints
        cursor.execute("DELETE FROM Constraints")
        
        # Check which column names exist in the table
        cursor.execute("SHOW COLUMNS FROM Constraints")
        columns = [col[0] for col in cursor.fetchall()]
        
        # Use appropriate column names based on what exists in table
        if 'Constraint_Type' in columns:
            insert_query = """
                INSERT INTO Constraints (Constraint_Type, Value)
                VALUES (%s, %s)
            """
            constraint_col = 'Constraint_Type'
        else:
            # Use old column names
            insert_query = """
                INSERT INTO Constraints (ConstraintType, Value)
                VALUES (%s, %s)
            """
            constraint_col = 'ConstraintType'
        
        for _, row in df.iterrows():
            # Handle both column name formats from Excel
            constraint_type = str(row.get('Constraint_Type') or row.get('ConstraintType', ''))
            cursor.execute(insert_query, (
                constraint_type,
                str(row['Value'])
            ))
        
        connection.commit()
        print(f"Successfully imported {len(df)} constraints")
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error importing constraints: {e}")
        return False


def import_all_from_excel(excel_path):
    """
    Import all sheets from Excel file to database
    
    Args:
        excel_path (str): Path to Excel file
    """
    print(f"Starting Excel import from: {excel_path}")
    print("=" * 50)
    
    if not os.path.exists(excel_path):
        print(f"Error: Excel file not found at {excel_path}")
        return False
    
    # Import in order (respecting foreign key dependencies)
    results = {
        'Departments': import_departments(excel_path),
        'Batches': import_batches(excel_path),
        'Courses': import_courses(excel_path),
        'Faculty': import_faculty(excel_path),
        'Faculty_Course_Map': import_faculty_course_map(excel_path),
        'Rooms': import_rooms(excel_path),
        'TimeSlots': import_timeslots(excel_path),
        'Constraints': import_constraints(excel_path)
    }
    
    print("=" * 50)
    print("Import Summary:")
    for sheet, success in results.items():
        status = "✓" if success else "✗"
        print(f"{status} {sheet}")
    
    all_success = all(results.values())
    if all_success:
        print("\nAll data imported successfully!")
    else:
        print("\nSome imports failed. Please check the errors above.")
    
    return all_success


if __name__ == "__main__":
    # Example usage
    excel_file = "../data/Smart_Classroom_Master_Data.xlsx"
    import_all_from_excel(excel_file)
