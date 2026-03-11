"""
Timetable Scheduler Module
Rule-based scheduler for generating conflict-free timetables
"""

from db_config import get_db_connection
from collections import defaultdict
import json


class TimetableScheduler:
    """
    Simple rule-based scheduler for generating timetables
    Uses greedy approach: assign courses one by one, checking constraints
    """
    
    def __init__(self):
        self.connection = get_db_connection()
        self.faculty_schedule = defaultdict(set)  # {faculty_id: {(day, slot_id)}}
        self.room_schedule = defaultdict(set)     # {room_id: {(day, slot_id)}}
        self.faculty_hours = defaultdict(int)     # {faculty_id: total_hours}
        self.timetable = []                       # List of scheduled entries
        self.day_usage_count = defaultdict(int)   # Track assignments per day for balancing
        
    
    def load_data(self, semester=None, dept_id=None):
        """
        Load necessary data from database
        
        Args:
            semester (int): Filter by semester (optional)
            dept_id (str): Filter by department (optional)
        """
        if not self.connection:
            print("No database connection")
            return False
        
        cursor = self.connection.cursor(dictionary=True)
        
        # Load batches
        batch_query = "SELECT * FROM Batches WHERE 1=1"
        params = []
        if semester:
            batch_query += " AND Semester = %s"
            params.append(int(semester))
        if dept_id:
            batch_query += " AND UPPER(Dept_ID) = UPPER(%s)"
            params.append(str(dept_id))
        
        cursor.execute(batch_query, params)
        self.batches = cursor.fetchall()
        
        # Load courses
        course_query = "SELECT * FROM Courses WHERE 1=1"
        params = []
        if semester:
            course_query += " AND Semester = %s"
            params.append(int(semester))
        if dept_id:
            course_query += " AND UPPER(Dept_ID) = UPPER(%s)"
            params.append(str(dept_id))
        
        cursor.execute(course_query, params)
        self.courses = cursor.fetchall()
        
        # Load faculty
        cursor.execute("SELECT * FROM Faculty")
        self.faculty = {f['Faculty_ID']: f for f in cursor.fetchall()}
        
        # Load faculty-course mappings
        cursor.execute("SELECT * FROM Faculty_Course_Map ORDER BY Priority")
        self.faculty_course_map = defaultdict(list)
        for row in cursor.fetchall():
            # Handle both old and new column names
            course_code = row.get('Course_Code') or row.get('CourseCode') or row.get('course_code')
            faculty_id = row.get('Faculty_ID') or row.get('FacultyID') or row.get('faculty_id')
            if course_code and faculty_id:
                self.faculty_course_map[course_code].append(faculty_id)
        
        # Load rooms
        room_query = "SELECT * FROM Rooms WHERE 1=1"
        params = []
        if dept_id:
            room_query += " AND (UPPER(Dept_ID) = UPPER(%s) OR Dept_ID IS NULL)"
            params.append(str(dept_id))
        
        cursor.execute(room_query, params)
        self.rooms = cursor.fetchall()
        
        # Load time slots
        cursor.execute("SELECT * FROM TimeSlots ORDER BY Day, Start_Time")
        self.timeslots = cursor.fetchall()
        
        # Group timeslots by day (normalize day names first)
        day_normalization = {
            'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday',
            'Thu': 'Thursday', 'Thur': 'Thursday', 'Fri': 'Friday',
            'Sat': 'Saturday', 'Sun': 'Sunday'
        }
        
        self.timeslots_by_day = defaultdict(list)
        for slot in self.timeslots:
            day = slot.get('Day') or slot.get('day') or ''
            # Normalize day name
            normalized_day = day_normalization.get(day, day)
            self.timeslots_by_day[normalized_day].append(slot)
        
        # Sort days in proper order for better distribution
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        sorted_days = {}
        for day in day_order:
            if day in self.timeslots_by_day:
                sorted_days[day] = self.timeslots_by_day[day]
        # Add any remaining days not in the standard order
        for day in self.timeslots_by_day:
            if day not in sorted_days:
                sorted_days[day] = self.timeslots_by_day[day]
        self.timeslots_by_day = sorted_days
        
        print(f"Time slots grouped by day: {list(self.timeslots_by_day.keys())}")
        
        cursor.close()
        print(f"Loaded {len(self.batches)} batches, {len(self.courses)} courses, "
              f"{len(self.faculty)} faculty, {len(self.rooms)} rooms, "
              f"{len(self.timeslots)} time slots")
        return True
    
    
    def is_faculty_available(self, faculty_id, day, slot_id):
        """
        Check if faculty is available at given time slot
        
        Args:
            faculty_id (str): Faculty ID
            day (str): Day of week
            slot_id (str): Time slot ID
            
        Returns:
            bool: True if available
        """
        return (day, slot_id) not in self.faculty_schedule[faculty_id]
    
    
    def is_room_available(self, room_id, day, slot_id):
        """
        Check if room is available at given time slot
        
        Args:
            room_id (str): Room ID
            day (str): Day of week
            slot_id (str): Time slot ID
            
        Returns:
            bool: True if available
        """
        return (day, slot_id) not in self.room_schedule[room_id]
    
    
    def can_faculty_take_load(self, faculty_id, additional_hours):
        """
        Check if faculty can take additional hours without exceeding max load
        
        Args:
            faculty_id (str): Faculty ID
            additional_hours (int): Hours to add
            
        Returns:
            bool: True if within limit
        """
        if faculty_id not in self.faculty:
            return False
        
        faculty_data = self.faculty[faculty_id]
        # Helper to get value
        def get_value(d, key):
            return d.get(key) or d.get(key.upper()) or d.get(key.lower()) or d.get(key.replace('_', ''))
        
        max_load = get_value(faculty_data, 'Max_Load_Hours') or get_value(faculty_data, 'MaxLoadHours') or 20
        current_load = self.faculty_hours[faculty_id]
        return (current_load + additional_hours) <= max_load
    
    
    def find_suitable_room(self, course, batch, day, slot_id):
        """
        Find a suitable room for the course
        
        Args:
            course (dict): Course details
            batch (dict): Batch details
            day (str): Day of week
            slot_id (str): Time slot ID
            
        Returns:
            str: Room ID or None
        """
        # Helper function to get value from dict
        def get_value(d, key):
            return d.get(key) or d.get(key.upper()) or d.get(key.lower()) or d.get(key.replace('_', ''))
        
        # Get batch student count
        student_count = get_value(batch, 'Student_Count') or get_value(batch, 'StudentCount') or 0
        
        # Get course type
        course_type = get_value(course, 'Type') or 'Theory'
        
        # Filter rooms by type and availability
        suitable_rooms = []
        for room in self.rooms:
            # Get room values
            room_type = get_value(room, 'Room_Type') or get_value(room, 'RoomType') or ''
            room_capacity = get_value(room, 'Capacity') or 0
            room_id = get_value(room, 'Room_ID') or get_value(room, 'RoomID') or ''
            room_dept = get_value(room, 'Dept_ID') or get_value(room, 'DeptID') or ''
            
            # Check room type matches course type
            if course_type == 'Lab' and room_type != 'Lab':
                continue
            if course_type == 'Theory' and room_type != 'Classroom':
                continue
            
            # Check capacity
            # For labs, allow splitting (can use room with at least 50% capacity)
            # For theory, require full capacity
            if course_type == 'Lab':
                # Labs can be split - allow room with at least half capacity
                min_capacity = max(1, student_count // 2)  # At least half the batch
                if room_capacity < min_capacity:
                    continue
            else:
                # Theory classes need full capacity
                if room_capacity < student_count:
                    continue
            
            # Check availability
            if not self.is_room_available(room_id, day, slot_id):
                continue
            
            # Prefer same department room
            batch_dept = get_value(batch, 'Dept_ID') or get_value(batch, 'DeptID') or ''
            priority = 0
            if room_dept == batch_dept:
                priority = 1
            
            suitable_rooms.append((priority, room))
        
        # Sort by priority (same dept first), then by capacity
        suitable_rooms.sort(key=lambda x: (-x[0], get_value(x[1], 'Capacity') or 0))
        
        if suitable_rooms:
            room = suitable_rooms[0][1]
            return get_value(room, 'Room_ID') or get_value(room, 'RoomID')
        return None
    
    
    def assign_course_to_batch(self, course, batch):
        """
        Assign a course to a batch by finding suitable time slots
        
        Args:
            course (dict): Course details
            batch (dict): Batch details
            
        Returns:
            bool: True if successfully assigned
        """
        # Helper function to get value from dict (handle case variations)
        def get_value(d, key):
            return d.get(key) or d.get(key.upper()) or d.get(key.lower()) or d.get(key.replace('_', ''))
        
        # Get course code (handle different key formats)
        course_code = get_value(course, 'Course_Code') or get_value(course, 'CourseCode')
        if not course_code:
            print(f"Error: Course_Code not found in course data")
            return False
        
        # Get faculty for this course
        faculty_list = self.faculty_course_map.get(course_code, [])
        if not faculty_list:
            print(f"No faculty assigned to course {course_code}")
            return False
        
        # Try to assign hours per week
        hours_needed = get_value(course, 'Hours_Per_Week') or get_value(course, 'HoursPerWeek') or 3
        hours_assigned = 0
        
        # Get course type
        course_type = get_value(course, 'Type') or 'Theory'
        
        # For labs, try to assign consecutive slots
        if course_type == 'Lab':
            # Labs need consecutive slots - try to assign pairs of consecutive slots
            # Sort days by usage for better distribution
            days_list = sorted(self.timeslots_by_day.keys(), 
                             key=lambda d: self.day_usage_count.get(d, 0))
            
            for day in days_list:
                if hours_assigned >= hours_needed:
                    break
                
                slots = self.timeslots_by_day[day]
                
                # Try to find consecutive slot pairs
                for i in range(len(slots) - 1):
                    if hours_assigned >= hours_needed:
                        break
                    
                    slot1 = slots[i]
                    slot2 = slots[i + 1]
                    
                    # Helper to get slot ID
                    def get_slot_id(slot):
                        return slot.get('Slot_ID') or slot.get('SlotID') or slot.get('slot_id') or ''
                    
                    slot1_id = get_slot_id(slot1)
                    slot2_id = get_slot_id(slot2)
                    
                    if not (slot1_id and slot2_id):
                        continue
                    
                    # Try each faculty
                    for faculty_id in faculty_list:
                        # Check if faculty can take the load (2 hours for consecutive pair)
                        remaining_hours = hours_needed - hours_assigned
                        hours_to_assign = min(2, remaining_hours)
                        
                        if not self.can_faculty_take_load(faculty_id, hours_to_assign):
                            continue
                        
                        if (self.is_faculty_available(faculty_id, day, slot1_id) and
                            self.is_faculty_available(faculty_id, day, slot2_id)):
                            
                            room_id = self.find_suitable_room(course, batch, day, slot1_id)
                            if room_id and self.is_room_available(room_id, day, slot2_id):
                                # Assign both slots
                                self._assign_slot(course, batch, faculty_id, room_id, day, slot1_id)
                                self._assign_slot(course, batch, faculty_id, room_id, day, slot2_id)
                                self.day_usage_count[day] += 2
                                hours_assigned += 2
                                break
                
                # If still need hours and couldn't find consecutive, try individual slots
                if hours_assigned < hours_needed:
                    for slot in slots:
                        if hours_assigned >= hours_needed:
                            break
                        
                        slot_id = get_slot_id(slot)
                        if not slot_id:
                            continue
                        
                        for faculty_id in faculty_list:
                            if not self.can_faculty_take_load(faculty_id, 1):
                                continue
                            
                            if self.is_faculty_available(faculty_id, day, slot_id):
                                room_id = self.find_suitable_room(course, batch, day, slot_id)
                                if room_id:
                                    self._assign_slot(course, batch, faculty_id, room_id, day, slot_id)
                                    self.day_usage_count[day] += 1
                                    hours_assigned += 1
                                    break
        else:
            # Theory courses - assign individual slots
            # Distribute across days for better balance (prefer less-used days)
            days_list = list(self.timeslots_by_day.keys())
            if not days_list:
                return False
            
            # Create a list of all available (day, slot) pairs
            # Sort by day usage count (prefer days with fewer assignments)
            all_slots = []
            for day in days_list:
                for slot in self.timeslots_by_day[day]:
                    slot_id = slot.get('Slot_ID') or slot.get('SlotID') or slot.get('slot_id') or ''
                    if slot_id:
                        all_slots.append((day, slot, slot_id, self.day_usage_count[day]))
            
            # Sort by usage count (days with fewer assignments first), then by day order
            day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            all_slots.sort(key=lambda x: (x[3], day_order.index(x[0]) if x[0] in day_order else 999))
            
            # Try to assign slots, preferring less-used days
            max_iterations = len(all_slots) * 3
            iteration = 0
            
            while hours_assigned < hours_needed and iteration < max_iterations:
                # Find next available slot (starting from least-used days)
                assigned_this_iteration = False
                
                for day, slot, slot_id, usage_count in all_slots:
                    if hours_assigned >= hours_needed:
                        break
                    
                    # Try each faculty
                    for faculty_id in faculty_list:
                        if not self.can_faculty_take_load(faculty_id, 1):
                            continue
                        
                        if self.is_faculty_available(faculty_id, day, slot_id):
                            room_id = self.find_suitable_room(course, batch, day, slot_id)
                            if room_id:
                                self._assign_slot(course, batch, faculty_id, room_id, day, slot_id)
                                self.day_usage_count[day] += 1
                                hours_assigned += 1
                                assigned_this_iteration = True
                                # Re-sort to maintain balance
                                all_slots.sort(key=lambda x: (x[3], day_order.index(x[0]) if x[0] in day_order else 999))
                                break
                    
                    if assigned_this_iteration:
                        break
                
                iteration += 1
                if not assigned_this_iteration:
                    # No more slots available, break
                    break
        
        if hours_assigned > 0:
            batch_id = get_value(batch, 'Batch_ID') or get_value(batch, 'BatchID') or 'Unknown'
            print(f"Assigned {hours_assigned}/{hours_needed} hours for {course_code} to {batch_id}")
            return True
        else:
            batch_id = get_value(batch, 'Batch_ID') or get_value(batch, 'BatchID') or 'Unknown'
            print(f"Failed to assign {course_code} to {batch_id}")
            return False
    
    
    def _assign_slot(self, course, batch, faculty_id, room_id, day, slot_id):
        """
        Internal method to assign a time slot
        
        Args:
            course (dict): Course details
            batch (dict): Batch details
            faculty_id (str): Faculty ID
            room_id (str): Room ID
            day (str): Day of week
            slot_id (str): Time slot ID
        """
        # Helper function to get value from dict
        def get_value(d, key):
            return d.get(key) or d.get(key.upper()) or d.get(key.lower()) or d.get(key.replace('_', ''))
        
        # Mark faculty and room as busy
        self.faculty_schedule[faculty_id].add((day, slot_id))
        self.room_schedule[room_id].add((day, slot_id))
        self.faculty_hours[faculty_id] += 1
        
        # Add to timetable
        entry = {
            'Batch_ID': get_value(batch, 'Batch_ID') or get_value(batch, 'BatchID'),
            'Course_Code': get_value(course, 'Course_Code') or get_value(course, 'CourseCode'),
            'Faculty_ID': faculty_id,
            'Room_ID': room_id,
            'Slot_ID': slot_id,
            'Day': day,
            'Semester': get_value(batch, 'Semester') or 1
        }
        self.timetable.append(entry)
    
    
    def generate_timetable(self, semester=None, dept_id=None):
        """
        Generate timetable for given semester/department
        
        Args:
            semester (int): Semester to generate for (optional)
            dept_id (str): Department ID to generate for (optional)
            
        Returns:
            list: Generated timetable entries
        """
        print(f"\nGenerating timetable (Semester: {semester}, Dept: {dept_id})...")
        
        if not self.load_data(semester, dept_id):
            return []
        
        # Reset state
        self.faculty_schedule.clear()
        self.room_schedule.clear()
        self.faculty_hours.clear()
        self.timetable.clear()
        self.day_usage_count.clear()  # Reset day usage tracking
        
        # Helper function to get value from dict
        def get_value(d, key):
            return d.get(key) or d.get(key.upper()) or d.get(key.lower()) or d.get(key.replace('_', ''))
        
        # Group courses by batch
        courses_by_batch = defaultdict(list)
        for course in self.courses:
            # Find batches for this course (same dept and semester)
            course_dept = get_value(course, 'Dept_ID') or get_value(course, 'DeptID')
            course_sem = get_value(course, 'Semester') or 0
            
            for batch in self.batches:
                batch_dept = get_value(batch, 'Dept_ID') or get_value(batch, 'DeptID')
                batch_sem = get_value(batch, 'Semester') or 0
                batch_id = get_value(batch, 'Batch_ID') or get_value(batch, 'BatchID')
                
                if (batch_dept == course_dept and batch_sem == course_sem):
                    courses_by_batch[batch_id].append(course)
        
        # Assign courses to batches
        total_assignments = 0
        for batch_id, courses in courses_by_batch.items():
            # Find batch by ID (handle case variations)
            batch = None
            for b in self.batches:
                b_id = get_value(b, 'Batch_ID') or get_value(b, 'BatchID')
                if b_id == batch_id:
                    batch = b
                    break
            
            if not batch:
                continue
                
            for course in courses:
                if self.assign_course_to_batch(course, batch):
                    total_assignments += 1
        
        print(f"\nTimetable generation complete. Total assignments: {total_assignments}")
        return self.timetable
    
    
    def save_timetable_to_db(self):
        """
        Save generated timetable to database
        """
        if not self.connection or not self.timetable:
            print("No timetable to save")
            return False
        
        cursor = self.connection.cursor()
        
        # Clear existing timetable (optional)
        cursor.execute("DELETE FROM Timetable")
        
        # Insert new timetable entries
        insert_query = """
            INSERT INTO Timetable (Batch_ID, Course_Code, Faculty_ID, Room_ID, Slot_ID, Day, Semester)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        for entry in self.timetable:
            cursor.execute(insert_query, (
                entry['Batch_ID'],
                entry['Course_Code'],
                entry['Faculty_ID'],
                entry['Room_ID'],
                entry['Slot_ID'],
                entry['Day'],
                entry['Semester']
            ))
        
        self.connection.commit()
        print(f"Saved {len(self.timetable)} timetable entries to database")
        cursor.close()
        return True
    
    
    def get_timetable_json(self):
        """
        Get timetable as JSON string
        
        Returns:
            str: JSON representation of timetable
        """
        return json.dumps(self.timetable, indent=2, default=str)
    
    
    def close(self):
        """
        Close database connection
        """
        if self.connection:
            self.connection.close()


def generate_timetable(semester=None, dept_id=None):
    """
    Convenience function to generate timetable
    
    Args:
        semester (int): Semester to generate for
        dept_id (str): Department ID to generate for
        
    Returns:
        list: Generated timetable
    """
    scheduler = TimetableScheduler()
    try:
        timetable = scheduler.generate_timetable(semester, dept_id)
        scheduler.save_timetable_to_db()
        return timetable
    finally:
        scheduler.close()


if __name__ == "__main__":
    # Example usage
    scheduler = TimetableScheduler()
    timetable = scheduler.generate_timetable(semester=3)
    print("\nGenerated Timetable:")
    print(scheduler.get_timetable_json())
    scheduler.save_timetable_to_db()
    scheduler.close()
