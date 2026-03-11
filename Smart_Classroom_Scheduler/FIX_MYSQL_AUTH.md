# 🔧 Fix MySQL Authentication Issue

## Problem
If you see: `Access denied for user 'root'@'localhost'` (Error 1698)

This usually means MySQL root user is using socket authentication instead of password authentication.

---

## ✅ Solution: Change Root User Authentication

### In MySQL Terminal:

```sql
-- Connect to MySQL (you might need to use sudo)
sudo mysql -u root

-- Or if you can connect with password:
mysql -u root -p
-- Enter password: StrongPassword123
```

Then run:

```sql
-- Change authentication method
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'StrongPassword123';

-- Flush privileges
FLUSH PRIVILEGES;

-- Verify
SELECT user, host, plugin FROM mysql.user WHERE user='root';
```

You should see `mysql_native_password` in the plugin column.

---

## Alternative: Create New User (If above doesn't work)

```sql
-- Create new user with password authentication
CREATE USER 'scheduler_user'@'localhost' IDENTIFIED BY 'StrongPassword123';

-- Grant all privileges on Jithu database
GRANT ALL PRIVILEGES ON Jithu.* TO 'scheduler_user'@'localhost';

-- Flush privileges
FLUSH PRIVILEGES;
```

Then update `backend/db_config.py`:
```python
'user': 'scheduler_user',
'password': 'StrongPassword123',
```

---

## Test Connection

After fixing authentication, test:

```bash
cd /home/sjithu/Desktop/Smart_Classroom_Scheduler/backend
python3 -c "from db_config import test_connection; test_connection()"
```

Should show: `Successfully connected to MySQL database`

---

## Quick Fix Commands

**In MySQL Terminal:**
```sql
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'StrongPassword123';
FLUSH PRIVILEGES;
```

Then test connection again!
