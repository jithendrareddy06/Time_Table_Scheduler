-- Smart Classroom Scheduler Database Schema
-- MySQL Database Schema for Timetable Management System

-- Create database (uncomment if needed)
-- CREATE DATABASE IF NOT EXISTS smart_classroom_scheduler;
-- USE smart_classroom_scheduler;

-- Departments Table
CREATE TABLE IF NOT EXISTS Departments (
    Dept_ID VARCHAR(50) PRIMARY KEY,
    Dept_Name VARCHAR(100) NOT NULL,
    Program_Type VARCHAR(50)
);

-- Batches Table
CREATE TABLE IF NOT EXISTS Batches (
    Batch_ID VARCHAR(50) PRIMARY KEY,
    Dept_ID VARCHAR(50) NOT NULL,
    Semester INT NOT NULL,
    Section VARCHAR(10) NOT NULL,
    Student_Count INT DEFAULT 0,
    FOREIGN KEY (Dept_ID) REFERENCES Departments(Dept_ID) ON DELETE CASCADE
);

-- Courses Table
CREATE TABLE IF NOT EXISTS Courses (
    Course_Code VARCHAR(50) PRIMARY KEY,
    Course_Name VARCHAR(200) NOT NULL,
    Dept_ID VARCHAR(50) NOT NULL,
    Semester INT NOT NULL,
    Type ENUM('Theory', 'Lab') NOT NULL,
    Hours_Per_Week INT NOT NULL,
    Is_Elective BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (Dept_ID) REFERENCES Departments(Dept_ID) ON DELETE CASCADE
);

-- Faculty Table
CREATE TABLE IF NOT EXISTS Faculty (
    Faculty_ID VARCHAR(50) PRIMARY KEY,
    Faculty_Name VARCHAR(100) NOT NULL,
    Dept_ID VARCHAR(50) NOT NULL,
    Max_Load_Hours INT NOT NULL DEFAULT 20,
    Preferred_Days VARCHAR(100),
    FOREIGN KEY (Dept_ID) REFERENCES Departments(Dept_ID) ON DELETE CASCADE
);

-- Faculty_Course_Map Table (Many-to-Many relationship)
CREATE TABLE IF NOT EXISTS Faculty_Course_Map (
    Faculty_ID VARCHAR(50) NOT NULL,
    Course_Code VARCHAR(50) NOT NULL,
    Priority INT DEFAULT 1,
    PRIMARY KEY (Faculty_ID, Course_Code),
    FOREIGN KEY (Faculty_ID) REFERENCES Faculty(Faculty_ID) ON DELETE CASCADE,
    FOREIGN KEY (Course_Code) REFERENCES Courses(Course_Code) ON DELETE CASCADE
);

-- Rooms Table
CREATE TABLE IF NOT EXISTS Rooms (
    Room_ID VARCHAR(50) PRIMARY KEY,
    Room_Type ENUM('Classroom', 'Lab') NOT NULL,
    Capacity INT NOT NULL,
    Dept_ID VARCHAR(50),
    FOREIGN KEY (Dept_ID) REFERENCES Departments(Dept_ID) ON DELETE SET NULL
);

-- TimeSlots Table
CREATE TABLE IF NOT EXISTS TimeSlots (
    Slot_ID VARCHAR(50) PRIMARY KEY,
    Day VARCHAR(20) NOT NULL,
    Start_Time TIME NOT NULL,
    End_Time TIME NOT NULL
);

-- Constraints Table
CREATE TABLE IF NOT EXISTS Constraints (
    Constraint_ID INT AUTO_INCREMENT PRIMARY KEY,
    Constraint_Type VARCHAR(100) NOT NULL,
    Value VARCHAR(200) NOT NULL
);

-- Timetable Table (Generated Schedule)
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
);

-- Indexes for better query performance
CREATE INDEX idx_batch_semester ON Batches(Dept_ID, Semester);
CREATE INDEX idx_course_semester ON Courses(Dept_ID, Semester);
CREATE INDEX idx_timetable_semester ON Timetable(Semester);
CREATE INDEX idx_timetable_day ON Timetable(Day);
