#!/usr/bin/env python3
"""
Simple Data Import Script
Imports Excel data to MySQL database
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

from excel_importer import import_all_from_excel

def main():
    print("=" * 60)
    print("Smart Classroom Scheduler - Data Import Tool")
    print("=" * 60)
    print()
    
    # Default Excel file path
    default_path = "../data/Smart_Classroom_Master_Data.xlsx"
    
    # Check if file exists
    if not os.path.exists(default_path):
        print(f"❌ Excel file not found: {default_path}")
        print()
        print("Please:")
        print("1. Place your Excel file at: data/Smart_Classroom_Master_Data.xlsx")
        print("2. Or create sample data by running: python3 create_sample_excel.py")
        return False
    
    print(f"📄 Found Excel file: {default_path}")
    print()
    print("Starting import...")
    print("-" * 60)
    
    # Import data
    success = import_all_from_excel(default_path)
    
    print("-" * 60)
    
    if success:
        print()
        print("✅ SUCCESS! All data imported successfully!")
        print()
        print("Next steps:")
        print("1. Start backend: python3 app.py")
        print("2. Open frontend/index.html in browser")
        print("3. Click 'View Departments' to verify data")
    else:
        print()
        print("❌ Some errors occurred during import.")
        print("Please check the error messages above.")
    
    return success

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nImport cancelled by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
