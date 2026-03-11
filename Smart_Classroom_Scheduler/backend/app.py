"""
Flask Application
Main backend API for Smart Classroom Scheduler
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from db_config import get_db_connection
from excel_importer import import_all_from_excel
from scheduler.scheduler import generate_timetable
import os
import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests


@app.route('/')
def index():
    """
    Root endpoint - API information
    """
    return jsonify({
        'message': 'Smart Classroom Scheduler API',
        'version': '1.0',
        'endpoints': {
            '/departments': 'GET - List all departments',
            '/courses': 'GET - List all courses',
            '/faculty': 'GET - List all faculty',
            '/batches': 'GET - List all batches',
            '/rooms': 'GET - List all rooms',
            '/timeslots': 'GET - List all time slots',
            '/timetable': 'GET - Get generated timetable',
            '/import': 'POST - Import data from Excel',
            '/generate': 'POST - Generate timetable'
        }
    })


@app.route('/departments', methods=['GET'])
def get_departments():
    """
    Get all departments
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Departments ORDER BY Dept_ID")
        departments = cursor.fetchall()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(departments),
            'data': departments
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/courses', methods=['GET'])
def get_courses():
    """
    Get all courses
    Optional query parameters: semester, dept_id
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT * FROM Courses WHERE 1=1"
        params = []
        
        semester = request.args.get('semester')
        dept_id = request.args.get('dept_id')
        
        if semester:
            query += " AND Semester = %s"
            params.append(int(semester))
        
        if dept_id:
            query += " AND Dept_ID = %s"
            params.append(dept_id)
        
        query += " ORDER BY Semester, Course_Code"
        
        cursor.execute(query, params)
        courses = cursor.fetchall()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(courses),
            'data': courses
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/faculty', methods=['GET'])
def get_faculty():
    """
    Get all faculty
    Optional query parameter: dept_id
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT * FROM Faculty WHERE 1=1"
        params = []
        
        dept_id = request.args.get('dept_id')
        if dept_id:
            query += " AND Dept_ID = %s"
            params.append(dept_id)
        
        query += " ORDER BY Faculty_ID"
        
        cursor.execute(query, params)
        faculty = cursor.fetchall()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(faculty),
            'data': faculty
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/batches', methods=['GET'])
def get_batches():
    """
    Get all batches
    Optional query parameters: semester, dept_id
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT * FROM Batches WHERE 1=1"
        params = []
        
        semester = request.args.get('semester')
        dept_id = request.args.get('dept_id')
        
        if semester:
            query += " AND Semester = %s"
            params.append(int(semester))
        
        if dept_id:
            query += " AND Dept_ID = %s"
            params.append(dept_id)
        
        query += " ORDER BY Semester, Batch_ID"
        
        cursor.execute(query, params)
        batches = cursor.fetchall()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(batches),
            'data': batches
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/rooms', methods=['GET'])
def get_rooms():
    """
    Get all rooms
    Optional query parameter: dept_id
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = "SELECT * FROM Rooms WHERE 1=1"
        params = []
        
        dept_id = request.args.get('dept_id')
        if dept_id:
            query += " AND (Dept_ID = %s OR Dept_ID IS NULL)"
            params.append(dept_id)
        
        query += " ORDER BY Room_ID"
        
        cursor.execute(query, params)
        rooms = cursor.fetchall()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(rooms),
            'data': rooms
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/timeslots', methods=['GET'])
def get_timeslots():
    """
    Get all time slots
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM TimeSlots ORDER BY Day, Start_Time")
        timeslots = cursor.fetchall()
        
        # Convert timedelta objects to strings for JSON serialization
        def format_time(td):
            if isinstance(td, datetime.timedelta):
                total_seconds = int(td.total_seconds())
                hours = total_seconds // 3600
                minutes = (total_seconds % 3600) // 60
                seconds = total_seconds % 60
                return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            return td
        
        for slot in timeslots:
            for time_key in ['Start_Time', 'End_Time', 'start_time', 'end_time']:
                if time_key in slot:
                    slot[time_key] = format_time(slot[time_key])
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(timeslots),
            'data': timeslots
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/timetable', methods=['GET'])
def get_timetable():
    """
    Get generated timetable
    Optional query parameters: semester, dept_id, batch_id
    """
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = """
            SELECT t.*, 
                   b.Section, b.Student_Count,
                   c.Course_Name, c.Type as Course_Type,
                   f.Faculty_Name,
                   r.Room_Type, r.Capacity,
                   ts.Day, ts.Start_Time, ts.End_Time
            FROM Timetable t
            JOIN Batches b ON t.Batch_ID = b.Batch_ID
            JOIN Courses c ON t.Course_Code = c.Course_Code
            JOIN Faculty f ON t.Faculty_ID = f.Faculty_ID
            JOIN Rooms r ON t.Room_ID = r.Room_ID
            JOIN TimeSlots ts ON t.Slot_ID = ts.Slot_ID
            WHERE 1=1
        """
        params = []
        
        semester = request.args.get('semester')
        dept_id = request.args.get('dept_id')
        batch_id = request.args.get('batch_id')
        
        if semester:
            query += " AND t.Semester = %s"
            params.append(int(semester))
        
        if dept_id:
            query += " AND b.Dept_ID = %s"
            params.append(dept_id)
        
        if batch_id:
            query += " AND t.Batch_ID = %s"
            params.append(batch_id)
        
        query += " ORDER BY t.Day, ts.Start_Time, t.Batch_ID"
        
        cursor.execute(query, params)
        timetable = cursor.fetchall()
        
        # Convert timedelta objects to strings for JSON serialization
        for entry in timetable:
            # Helper function to convert timedelta to HH:MM:SS
            def format_time(td):
                if isinstance(td, datetime.timedelta):
                    total_seconds = int(td.total_seconds())
                    hours = total_seconds // 3600
                    minutes = (total_seconds % 3600) // 60
                    seconds = total_seconds % 60
                    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
                return td
            
            # Handle both uppercase and lowercase keys
            for time_key in ['Start_Time', 'End_Time', 'start_time', 'end_time']:
                if time_key in entry:
                    entry[time_key] = format_time(entry[time_key])
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'count': len(timetable),
            'data': timetable
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/import', methods=['POST'])
def import_excel():
    """
    Import data from Excel file
    Expects JSON with 'file_path' or uses default path
    """
    try:
        data = request.get_json() or {}
        file_path = data.get('file_path', '../data/Smart_Classroom_Master_Data.xlsx')
        
        # Convert relative path to absolute if needed
        if not os.path.isabs(file_path):
            # If path starts with 'data/', resolve from project root
            if file_path.startswith('data/'):
                project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                file_path = os.path.join(project_root, file_path)
            else:
                # Otherwise resolve relative to backend directory
                file_path = os.path.join(os.path.dirname(__file__), file_path)
        
        # Normalize the path
        file_path = os.path.normpath(file_path)
        
        if not os.path.exists(file_path):
            return jsonify({
                'success': False,
                'error': f'Excel file not found: {file_path}'
            }), 404
        
        success = import_all_from_excel(file_path)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Data imported successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Some data failed to import. Check server logs.'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/generate', methods=['POST'])
def generate():
    """
    Generate timetable
    Expects JSON with optional 'semester' and 'dept_id'
    """
    try:
        data = request.get_json() or {}
        semester = data.get('semester')
        dept_id = data.get('dept_id')
        
        timetable = generate_timetable(semester=semester, dept_id=dept_id)
        
        return jsonify({
            'success': True,
            'message': 'Timetable generated successfully',
            'count': len(timetable),
            'data': timetable
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("Starting Smart Classroom Scheduler API...")
    print("API will be available at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
