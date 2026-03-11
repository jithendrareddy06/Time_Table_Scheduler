"""
Database Configuration Module
Handles MySQL database connection for Smart Classroom Scheduler
"""

import mysql.connector
from mysql.connector import Error
import os

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'database': 'Jithu',  # Your database name
    'user': 'root',
    'password': 'StrongPassword123',  # Your MySQL password
    'port': 3306,
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}


def get_db_connection():
    """
    Create and return a MySQL database connection
    
    Returns:
        mysql.connector.connection: Database connection object
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        print(f"Trying to connect to database: {DB_CONFIG['database']}")
        print(f"User: {DB_CONFIG['user']}")
        print("\nIf you see 'Access denied' error:")
        print("1. Verify password is correct")
        print("2. Check if MySQL root user uses password authentication")
        print("3. Try: ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'StrongPassword123';")
        return None


def test_connection():
    """
    Test database connection
    """
    connection = get_db_connection()
    if connection:
        print("Successfully connected to MySQL database")
        connection.close()
        return True
    else:
        print("Failed to connect to MySQL database")
        return False


def execute_sql_file(sql_file_path):
    """
    Execute SQL file to create database schema
    
    Args:
        sql_file_path (str): Path to SQL file
    """
    connection = get_db_connection()
    if not connection:
        print("Cannot execute SQL file: No database connection")
        return False
    
    try:
        cursor = connection.cursor()
        
        # Read SQL file
        with open(sql_file_path, 'r', encoding='utf-8') as file:
            sql_script = file.read()
        
        # Split by semicolon and execute each statement
        statements = [s.strip() for s in sql_script.split(';') if s.strip()]
        
        for statement in statements:
            if statement:
                cursor.execute(statement)
        
        connection.commit()
        print(f"Successfully executed SQL file: {sql_file_path}")
        return True
        
    except Error as e:
        print(f"Error executing SQL file: {e}")
        connection.rollback()
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


if __name__ == "__main__":
    # Test database connection
    test_connection()
