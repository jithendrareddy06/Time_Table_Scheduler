// Smart Classroom Scheduler - Frontend JavaScript

const API_BASE_URL = 'http://localhost:5000';

// Tab Management
function showTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(`${tabName}-tab`).classList.add('active');
    
    // Activate corresponding button
    if (event && event.target) {
        event.target.classList.add('active');
    } else {
        // Find button by tab name
        document.querySelectorAll('.tab-btn').forEach(btn => {
            if (btn.textContent.toLowerCase().includes(tabName.toLowerCase())) {
                btn.classList.add('active');
            }
        });
    }
    
    // Auto-load timetable when timetable tab is opened
    if (tabName === 'timetable') {
        setTimeout(() => {
            loadTimetableFromTab();
        }, 300);
    }
}

// API Helper Functions
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        
        if (data) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.error || 'API request failed');
        }
        
        return result;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// Import Excel Data
async function importData() {
    const statusDiv = document.getElementById('import-status');
    statusDiv.className = 'status info';
    statusDiv.textContent = 'Importing data... Please wait.';
    statusDiv.style.display = 'block';
    
    try {
        // Use absolute path from backend directory
        const result = await apiCall('/import', 'POST', {
            file_path: 'data/Smart_Classroom_Master_Data.xlsx'
        });
        
        statusDiv.className = 'status success';
        statusDiv.textContent = result.message || 'Data imported successfully!';
    } catch (error) {
        statusDiv.className = 'status error';
        statusDiv.textContent = `Error: ${error.message}`;
    }
}

// Load Departments
async function loadDepartments() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading departments...</p></div>';
    
    try {
        const result = await apiCall('/departments');
        displayData(result.data, displayDiv, 'Departments');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Courses
async function loadCourses() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading courses...</p></div>';
    
    try {
        const result = await apiCall('/courses');
        displayData(result.data, displayDiv, 'Courses');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Faculty
async function loadFaculty() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading faculty...</p></div>';
    
    try {
        const result = await apiCall('/faculty');
        displayData(result.data, displayDiv, 'Faculty');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Batches
async function loadBatches() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading batches...</p></div>';
    
    try {
        const result = await apiCall('/batches');
        displayData(result.data, displayDiv, 'Batches');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Rooms
async function loadRooms() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading rooms...</p></div>';
    
    try {
        const result = await apiCall('/rooms');
        displayData(result.data, displayDiv, 'Rooms');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Time Slots
async function loadTimeSlots() {
    const displayDiv = document.getElementById('data-display');
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading time slots...</p></div>';
    
    try {
        const result = await apiCall('/timeslots');
        displayData(result.data, displayDiv, 'Time Slots');
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Display Data in Table
function displayData(data, container, title) {
    if (!data || data.length === 0) {
        container.innerHTML = `<div class="empty-state"><h3>No ${title} Found</h3><p>The database is empty. Please import data first.</p></div>`;
        return;
    }
    
    const keys = Object.keys(data[0]);
    
    let html = `<h3>${title} (${data.length} records)</h3>`;
    html += '<table><thead><tr>';
    
    keys.forEach(key => {
        html += `<th>${key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}</th>`;
    });
    
    html += '</tr></thead><tbody>';
    
    data.forEach(row => {
        html += '<tr>';
        keys.forEach(key => {
            let value = row[key];
            if (value === null || value === undefined) {
                value = '-';
            } else if (typeof value === 'boolean') {
                value = value ? 'Yes' : 'No';
            }
            html += `<td>${value}</td>`;
        });
        html += '</tr>';
    });
    
    html += '</tbody></table>';
    container.innerHTML = html;
}

// Generate Timetable
async function generateTimetable() {
    const statusDiv = document.getElementById('generate-status');
    const semester = document.getElementById('semester')?.value || null;
    const deptId = document.getElementById('dept-id')?.value || null;
    
    statusDiv.className = 'status info';
    statusDiv.textContent = 'Generating timetable... This may take a moment.';
    statusDiv.style.display = 'block';
    
    try {
        const data = {};
        if (semester) data.semester = parseInt(semester);
        if (deptId) data.dept_id = deptId;
        
        const result = await apiCall('/generate', 'POST', data);
        
        statusDiv.className = 'status success';
        statusDiv.textContent = `Timetable generated successfully! ${result.count} entries created.`;
        
        // Auto-switch to timetable tab and load
        setTimeout(() => {
            showTab('timetable');
            // Update tab button active state
            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.classList.remove('active');
                if (btn.textContent.includes('Timetable')) {
                    btn.classList.add('active');
                }
            });
            loadTimetableFromTab();
        }, 1000);
    } catch (error) {
        statusDiv.className = 'status error';
        statusDiv.textContent = `Error: ${error.message}`;
    }
}

// Load Timetable
async function loadTimetable() {
    const displayDiv = document.getElementById('timetable-display');
    if (!displayDiv) return;
    
    displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading timetable...</p></div>';
    
    try {
        const filterSemester = document.getElementById('filter-semester')?.value || null;
        const filterDept = document.getElementById('filter-dept')?.value || null;
        
        let endpoint = '/timetable';
        const params = [];
        if (filterSemester) params.push(`semester=${filterSemester}`);
        if (filterDept) params.push(`dept_id=${filterDept}`);
        if (params.length > 0) endpoint += '?' + params.join('&');
        
        const result = await apiCall(endpoint);
        displayTimetable(result.data, displayDiv);
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Load Timetable from Timetable Tab
async function loadTimetableFromTab(refresh = false) {
    const displayDiv = document.getElementById('timetable-display-main');
    if (!displayDiv) return;
    
    if (refresh || displayDiv.innerHTML === '') {
        displayDiv.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading timetable...</p></div>';
    }
    
    try {
        const filterSemester = document.getElementById('timetable-semester')?.value || null;
        const filterDept = document.getElementById('timetable-dept')?.value || null;
        const filterBatch = document.getElementById('timetable-batch')?.value || null;
        
        let endpoint = '/timetable';
        const params = [];
        if (filterSemester) params.push(`semester=${filterSemester}`);
        if (filterDept) params.push(`dept_id=${filterDept}`);
        if (filterBatch) params.push(`batch_id=${filterBatch}`);
        if (params.length > 0) endpoint += '?' + params.join('&');
        
        const result = await apiCall(endpoint);
        displayTimetable(result.data, displayDiv);
    } catch (error) {
        displayDiv.innerHTML = `<div class="status error">Error: ${error.message}</div>`;
    }
}

// Display Timetable
function displayTimetable(data, container) {
    if (!data || data.length === 0) {
        container.innerHTML = '<div class="empty-state"><h3>No Timetable Found</h3><p>Please generate a timetable first using the Admin Panel.</p><button class="btn btn-primary" onclick="showTab(\'admin\')">Go to Admin Panel</button></div>';
        return;
    }
    
    // Group by day for better organization
    const groupedByDay = {};
    data.forEach(entry => {
        const getValue = (key) => entry[key] || entry[key.toLowerCase()] || '-';
        const day = getValue('Day');
        if (!groupedByDay[day]) {
            groupedByDay[day] = [];
        }
        groupedByDay[day].push(entry);
    });
    
    let html = `<div class="timetable-header">
        <h3>📅 Generated Timetable</h3>
        <p class="timetable-count">Total: ${data.length} entries</p>
    </div>`;
    
    // Sort days
    const dayOrder = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
    const sortedDays = Object.keys(groupedByDay).sort((a, b) => {
        const aIndex = dayOrder.indexOf(a);
        const bIndex = dayOrder.indexOf(b);
        if (aIndex === -1 && bIndex === -1) return a.localeCompare(b);
        if (aIndex === -1) return 1;
        if (bIndex === -1) return -1;
        return aIndex - bIndex;
    });
    
    sortedDays.forEach(day => {
        const dayEntries = groupedByDay[day];
        html += `<div class="day-section">
            <h4 class="day-header">${day} (${dayEntries.length} classes)</h4>
            <table class="timetable-table">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Batch</th>
                        <th>Section</th>
                        <th>Course</th>
                        <th>Faculty</th>
                        <th>Room</th>
                        <th>Type</th>
                    </tr>
                </thead>
                <tbody>`;
        
        // Sort by time
        dayEntries.sort((a, b) => {
            const getValue = (key, entry) => entry[key] || entry[key.toLowerCase()] || '';
            const timeA = getValue('Start_Time', a);
            const timeB = getValue('Start_Time', b);
            return timeA.localeCompare(timeB);
        });
        
        dayEntries.forEach(entry => {
            const getValue = (key) => entry[key] || entry[key.toLowerCase()] || '-';
            const courseType = getValue('Course_Type').toLowerCase();
            
            html += '<tr>';
            html += `<td class="time-cell">${getValue('Start_Time')} - ${getValue('End_Time')}</td>`;
            html += `<td>${getValue('Batch_ID')}</td>`;
            html += `<td>${getValue('Section')}</td>`;
            html += `<td class="course-cell"><strong>${getValue('Course_Code')}</strong><br><small>${getValue('Course_Name')}</small></td>`;
            html += `<td>${getValue('Faculty_Name') || getValue('Faculty_ID')}</td>`;
            html += `<td class="room-cell">${getValue('Room_ID')}<br><small>${getValue('Room_Type')}</small></td>`;
            html += `<td><span class="type-badge ${courseType}">${getValue('Course_Type')}</span></td>`;
            html += '</tr>';
        });
        
        html += '</tbody></table></div>';
    });
    
    container.innerHTML = html;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Smart Classroom Scheduler - Frontend Loaded');
    
    // Check API connection
    apiCall('/')
        .then(result => {
            console.log('API connected:', result.message);
            // Auto-load timetable if on timetable tab
            setTimeout(() => {
                if (document.getElementById('timetable-tab') && document.getElementById('timetable-tab').classList.contains('active')) {
                    loadTimetableFromTab();
                }
            }, 500);
        })
        .catch(error => {
            console.error('API connection failed:', error);
            alert('Warning: Cannot connect to backend API. Make sure Flask server is running on http://localhost:5000');
        });
});
