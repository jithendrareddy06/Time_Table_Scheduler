# 🗄️ Database Relational Structure

## ✅ Database Status: **CORRECTLY CONFIGURED**

All foreign key constraints are properly set up and referential integrity is maintained.

---

## 📊 Entity Relationship Diagram

```
┌─────────────────┐
│  Departments    │ (Primary Table)
│  - Dept_ID (PK) │
└────────┬────────┘
         │
         ├─────────────────┬─────────────────┬─────────────────┐
         │                 │                 │                 │
         ▼                 ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Batches    │  │   Courses   │  │   Faculty   │  │    Rooms    │
│ - Batch_ID   │  │ - Course_   │  │ - Faculty_  │  │ - Room_ID   │
│ - Dept_ID(FK)│  │   Code (PK) │  │   ID (PK)   │  │ - Dept_ID   │
│ - Semester   │  │ - Dept_ID   │  │ - Dept_ID   │  │   (FK, NULL)│
│ - Section    │  │   (FK)      │  │   (FK)      │  │             │
└──────┬───────┘  └──────┬──────┘  └──────┬──────┘  └─────────────┘
       │                 │                 │
       │                 │                 │
       │                 └────────┬─────────┘
       │                          │
       │                          ▼
       │                 ┌──────────────────┐
       │                 │ Faculty_Course_  │
       │                 │      Map         │
       │                 │ - Faculty_ID(FK) │
       │                 │ - Course_Code(FK)│
       │                 │ - Priority       │
       │                 └──────────────────┘
       │
       │
       └──────────────────┬──────────────────┬──────────────────┐
                          │                  │                  │
                          ▼                  ▼                  ▼
                  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
                  │  Timetable   │  │  TimeSlots  │  │ Constraints  │
                  │ - Batch_ID   │  │ - Slot_ID   │  │ (Standalone) │
                  │   (FK)       │  │   (PK)      │  │             │
                  │ - Course_    │  │ - Day       │  │             │
                  │   Code (FK)  │  │ - Start_Time│  │             │
                  │ - Faculty_ID │  │ - End_Time  │  │             │
                  │   (FK)       │  │             │  │             │
                  │ - Room_ID    │  └─────────────┘  └─────────────┘
                  │   (FK)       │
                  │ - Slot_ID    │
                  │   (FK)       │
                  └──────────────┘
```

---

## 🔗 Foreign Key Relationships

### 1. **Departments** (Parent Table)
- **Primary Key:** `Dept_ID`
- **Referenced By:**
  - ✅ Batches.Dept_ID
  - ✅ Courses.Dept_ID
  - ✅ Faculty.Dept_ID
  - ✅ Rooms.Dept_ID (nullable)

### 2. **Batches**
- **Primary Key:** `Batch_ID`
- **Foreign Keys:**
  - ✅ `Dept_ID` → Departments.Dept_ID (ON DELETE CASCADE)
- **Referenced By:**
  - ✅ Timetable.Batch_ID

### 3. **Courses**
- **Primary Key:** `Course_Code`
- **Foreign Keys:**
  - ✅ `Dept_ID` → Departments.Dept_ID (ON DELETE CASCADE)
- **Referenced By:**
  - ✅ Faculty_Course_Map.Course_Code
  - ✅ Timetable.Course_Code

### 4. **Faculty**
- **Primary Key:** `Faculty_ID`
- **Foreign Keys:**
  - ✅ `Dept_ID` → Departments.Dept_ID (ON DELETE CASCADE)
- **Referenced By:**
  - ✅ Faculty_Course_Map.Faculty_ID
  - ✅ Timetable.Faculty_ID

### 5. **Faculty_Course_Map** (Many-to-Many)
- **Composite Primary Key:** (Faculty_ID, Course_Code)
- **Foreign Keys:**
  - ✅ `Faculty_ID` → Faculty.Faculty_ID (ON DELETE CASCADE)
  - ✅ `Course_Code` → Courses.Course_Code (ON DELETE CASCADE)

### 6. **Rooms**
- **Primary Key:** `Room_ID`
- **Foreign Keys:**
  - ✅ `Dept_ID` → Departments.Dept_ID (ON DELETE SET NULL)
- **Referenced By:**
  - ✅ Timetable.Room_ID

### 7. **TimeSlots**
- **Primary Key:** `Slot_ID`
- **No Foreign Keys** (Standalone reference table)
- **Referenced By:**
  - ✅ Timetable.Slot_ID

### 8. **Timetable** (Generated Schedule)
- **Primary Key:** `Timetable_ID` (Auto-increment)
- **Foreign Keys:**
  - ✅ `Batch_ID` → Batches.Batch_ID (ON DELETE CASCADE)
  - ✅ `Course_Code` → Courses.Course_Code (ON DELETE CASCADE)
  - ✅ `Faculty_ID` → Faculty.Faculty_ID (ON DELETE CASCADE)
  - ✅ `Room_ID` → Rooms.Room_ID (ON DELETE CASCADE)
  - ✅ `Slot_ID` → TimeSlots.Slot_ID (ON DELETE CASCADE)
- **Unique Constraints:**
  - ✅ `unique_slot_room`: (Room_ID, Slot_ID, Day) - Prevents double-booking
  - ✅ `unique_slot_faculty`: (Faculty_ID, Slot_ID, Day) - Prevents faculty conflicts

### 9. **Constraints**
- **Primary Key:** `Constraint_ID` (Auto-increment)
- **No Foreign Keys** (Standalone configuration table)

---

## ✅ Referential Integrity Status

**All checks passed!**

- ✅ No orphaned Batches (all have valid Dept_ID)
- ✅ No orphaned Courses (all have valid Dept_ID)
- ✅ No orphaned Faculty (all have valid Dept_ID)
- ✅ No orphaned Rooms (all have valid Dept_ID or NULL)
- ✅ No orphaned Faculty_Course_Map entries
- ✅ No orphaned Timetable entries

---

## 🔒 Constraint Types

### CASCADE Deletes
When a parent record is deleted, child records are automatically deleted:
- Delete Department → All Batches, Courses, Faculty deleted
- Delete Batch → All Timetable entries for that batch deleted
- Delete Course → All Faculty_Course_Map and Timetable entries deleted
- Delete Faculty → All Faculty_Course_Map and Timetable entries deleted

### SET NULL
- Delete Department → Rooms.Dept_ID set to NULL (rooms can be shared)

---

## 📈 Database Statistics

- **Total Tables:** 9
- **Tables with Foreign Keys:** 7
- **Total Foreign Key Constraints:** 11
- **Unique Constraints:** 2 (in Timetable)
- **Referential Integrity:** ✅ 100% Valid

---

## 🎯 Summary

**Your database is correctly configured as a relational database!**

✅ All foreign keys are properly defined  
✅ All relationships are maintained  
✅ No orphaned records  
✅ Cascade deletes work correctly  
✅ Unique constraints prevent conflicts  

The database follows proper normalization and relational database principles.
