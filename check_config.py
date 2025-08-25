#!/usr/bin/env python3
"""
Configuration checker for cPanel deployment
Run this script to verify your setup is correct
"""

import os
import sys
import sqlite3
from pathlib import Path

def check_files():
    """Check if all required files exist"""
    print("=== File Check ===")
    required_files = [
        'passenger_wsgi.py',
        'api_server.py',
        'requirements.txt',
        'khmer_products.db',
        'index.html',
        'style.css',
        'script.js',
        '.htaccess'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} - Found")
        else:
            print(f"✗ {file} - Missing")
            missing_files.append(file)
    
    return len(missing_files) == 0

def check_database():
    """Check database connectivity"""
    print("\n=== Database Check ===")
    db_path = 'khmer_products.db'
    
    if not os.path.exists(db_path):
        print(f"✗ Database file not found: {db_path}")
        return False
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        expected_tables = ['manufacturers', 'products', 'categories']
        found_tables = [table[0] for table in tables]
        
        for table in expected_tables:
            if table in found_tables:
                print(f"✓ Table '{table}' - Found")
            else:
                print(f"✗ Table '{table}' - Missing")
        
        # Check record counts
        for table in expected_tables:
            if table in found_tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"  └─ {count} records in {table}")
        
        conn.close()
        print("✓ Database connection successful")
        return True
        
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False

def check_permissions():
    """Check file permissions"""
    print("\n=== Permission Check ===")
    
    files_to_check = {
        'khmer_products.db': 0o664,
        'passenger_wsgi.py': 0o644,
        'api_server.py': 0o644,
        'index.html': 0o644,
        '.htaccess': 0o644
    }
    
    all_good = True
    for file, expected_perm in files_to_check.items():
        if os.path.exists(file):
            actual_perm = oct(os.stat(file).st_mode)[-3:]
            expected_perm_str = oct(expected_perm)[-3:]
            
            if actual_perm == expected_perm_str:
                print(f"✓ {file} - Permissions OK ({actual_perm})")
            else:
                print(f"⚠ {file} - Permissions: {actual_perm} (expected: {expected_perm_str})")
                all_good = False
        else:
            print(f"✗ {file} - File not found")
            all_good = False
    
    return all_good

def check_python_modules():
    """Check if required Python modules are available"""
    print("\n=== Python Module Check ===")
    
    required_modules = [
        'flask',
        'flask_cors',
        'werkzeug',
        'sqlite3'
    ]
    
    missing_modules = []
    for module in required_modules:
        try:
            __import__(module)
            print(f"✓ {module} - Available")
        except ImportError:
            print(f"✗ {module} - Missing")
            missing_modules.append(module)
    
    return len(missing_modules) == 0

def check_wsgi_config():
    """Check WSGI configuration"""
    print("\n=== WSGI Configuration Check ===")
    
    try:
        # Try to import the WSGI application
        sys.path.insert(0, '.')
        from passenger_wsgi import application
        print("✓ WSGI application import successful")
        
        # Check if it's a Flask app
        if hasattr(application, 'run'):
            print("✓ Flask application detected")
            return True
        else:
            print("✗ Not a valid Flask application")
            return False
            
    except Exception as e:
        print(f"✗ WSGI import error: {e}")
        return False

def main():
    """Run all checks"""
    print("cPanel Deployment Configuration Checker")
    print("=" * 40)
    
    checks = [
        ("Files", check_files),
        ("Database", check_database),
        ("Permissions", check_permissions),
        ("Python Modules", check_python_modules),
        ("WSGI Config", check_wsgi_config)
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"\n✗ Error in {check_name} check: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "=" * 40)
    print("SUMMARY")
    print("=" * 40)
    
    all_passed = True
    for check_name, result in results:
        status = "PASS" if result else "FAIL"
        icon = "✓" if result else "✗"
        print(f"{icon} {check_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 All checks passed! Your application should work on cPanel.")
    else:
        print("⚠️  Some checks failed. Please review the issues above.")
    
    print("\nNext steps:")
    print("1. Upload all files to your cPanel public_html directory")
    print("2. Set up Python application in cPanel")
    print("3. Install requirements: pip install -r requirements.txt")
    print("4. Test your website")

if __name__ == '__main__':
    main()