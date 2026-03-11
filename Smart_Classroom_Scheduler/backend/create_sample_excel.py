"""
Sample Excel File Generator
Creates a sample Excel file with all required sheets for testing
"""

import pandas as pd
from datetime import time

# Create sample data for each sheet

# Departments
departments_data = {
    'Dept_ID': ['CSE', 'ECE', 'ME', 'CE'],
    'Dept_Name': ['Computer Science', 'Electronics', 'Mechanical', 'Civil'],
    'Program_Type': ['UG', 'UG', 'UG', 'UG']
}

# Batches
batches_data = {
    'Batch_ID': ['CSE-3-A', 'CSE-3-B', 'CSE-5-A', 'ECE-3-A'],
    'Dept_ID': ['CSE', 'CSE', 'CSE', 'ECE'],
    'Semester': [3, 3, 5, 3],
    'Section': ['A', 'B', 'A', 'A'],
    'Student_Count': [60, 55, 58, 50]
}

# Courses
courses_data = {
    'Course_Code': ['CS301', 'CS302', 'CS303', 'CS501', 'EC301'],
    'Course_Name': ['Data Structures', 'Database Systems', 'Operating Systems', 'Machine Learning', 'Digital Electronics'],
    'Dept_ID': ['CSE', 'CSE', 'CSE', 'CSE', 'ECE'],
    'Semester': [3, 3, 3, 5, 3],
    'Type': ['Theory', 'Theory', 'Lab', 'Theory', 'Theory'],
    'Hours_Per_Week': [3, 3, 2, 3, 3],
    'Is_Elective': [False, False, False, True, False]
}

# Faculty
faculty_data = {
    'Faculty_ID': ['F001', 'F002', 'F003', 'F004', 'F005'],
    'Faculty_Name': ['Dr. John Smith', 'Prof. Jane Doe', 'Dr. Robert Brown', 'Prof. Alice White', 'Dr. Mike Johnson'],
    'Dept_ID': ['CSE', 'CSE', 'CSE', 'CSE', 'ECE'],
    'Max_Load_Hours': [20, 18, 22, 20, 20],
    'Preferred_Days': ['Monday,Wednesday', 'Tuesday,Thursday', 'Monday,Friday', 'Wednesday,Friday', 'Tuesday,Thursday']
}

# Faculty_Course_Map
faculty_course_map_data = {
    'Faculty_ID': ['F001', 'F002', 'F003', 'F004', 'F001'],
    'Course_Code': ['CS301', 'CS302', 'CS303', 'CS501', 'CS301'],
    'Priority': [1, 1, 1, 1, 2]
}

# Rooms
rooms_data = {
    'Room_ID': ['R101', 'R102', 'R201', 'L101', 'L102', 'R301'],
    'Room_Type': ['Classroom', 'Classroom', 'Classroom', 'Lab', 'Lab', 'Classroom'],
    'Capacity': [60, 70, 80, 30, 40, 50],
    'Dept_ID': ['CSE', 'CSE', None, 'CSE', 'CSE', 'ECE']
}

# TimeSlots
timeslots_data = {
    'Slot_ID': ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8'],
    'Day': ['Monday', 'Monday', 'Tuesday', 'Tuesday', 'Wednesday', 'Wednesday', 'Thursday', 'Thursday'],
    'Start_Time': ['09:00:00', '10:30:00', '09:00:00', '10:30:00', '09:00:00', '10:30:00', '09:00:00', '10:30:00'],
    'End_Time': ['10:30:00', '12:00:00', '10:30:00', '12:00:00', '10:30:00', '12:00:00', '10:30:00', '12:00:00']
}

# Constraints
constraints_data = {
    'Constraint_Type': ['Max_Hours_Per_Day', 'Min_Break_Between_Classes', 'Preferred_Time_Slots'],
    'Value': ['6', '30 minutes', 'Morning slots preferred']
}

# Create DataFrames
df_departments = pd.DataFrame(departments_data)
df_batches = pd.DataFrame(batches_data)
df_courses = pd.DataFrame(courses_data)
df_faculty = pd.DataFrame(faculty_data)
df_faculty_course_map = pd.DataFrame(faculty_course_map_data)
df_rooms = pd.DataFrame(rooms_data)
df_timeslots = pd.DataFrame(timeslots_data)
df_constraints = pd.DataFrame(constraints_data)

# Create Excel file with multiple sheets
excel_file = '../data/Smart_Classroom_Master_Data.xlsx'

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    df_departments.to_excel(writer, sheet_name='Departments', index=False)
    df_batches.to_excel(writer, sheet_name='Batches', index=False)
    df_courses.to_excel(writer, sheet_name='Courses', index=False)
    df_faculty.to_excel(writer, sheet_name='Faculty', index=False)
    df_faculty_course_map.to_excel(writer, sheet_name='Faculty_Course_Map', index=False)
    df_rooms.to_excel(writer, sheet_name='Rooms', index=False)
    df_timeslots.to_excel(writer, sheet_name='TimeSlots', index=False)
    df_constraints.to_excel(writer, sheet_name='Constraints', index=False)

print(f"Sample Excel file created successfully: {excel_file}")
print("\nSheets created:")
print("  - Departments")
print("  - Batches")
print("  - Courses")
print("  - Faculty")
print("  - Faculty_Course_Map")
print("  - Rooms")
print("  - TimeSlots")
print("  - Constraints")
print("\nYou can now use this file to test the import functionality!")
