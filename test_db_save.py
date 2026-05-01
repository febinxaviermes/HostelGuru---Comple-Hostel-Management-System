#!/usr/bin/env python
"""
Diagnostic script to test if database saves are working properly
"""
import sys
import os
sys.path.insert(0, r'c:\Users\febin\OneDrive\Desktop\HostelMs')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HostelMS.settings')

import django
django.setup()

from accounts.models import Warden
from django.db import connection

print("=" * 70)
print("DATABASE DIAGNOSTIC TEST")
print("=" * 70)

# Check database status
print("\n1. DATABASE CONNECTION:")
with connection.cursor() as cursor:
    cursor.execute("SELECT 1")
    result = cursor.fetchone()
    print(f"   [OK] Database connected: {result}")

# Get a warden
warden = Warden.objects.first()
print(f"\n2. ORIGINAL DATA:")
print(f"   Warden: {warden.full_name} (ID: {warden.id})")
print(f"   Full Name: {warden.full_name}")
print(f"   Phone: {warden.phone}")

# Try to update
print(f"\n3. ATTEMPTING UPDATE:")
original_name = warden.full_name
test_name = "TEST NAME " + str(__import__('time').time())

warden.full_name = test_name
print(f"   Set full_name to: {test_name}")

try:
    warden.save()
    print(f"   [OK] save() executed without error")
except Exception as e:
    print(f"   [ERROR] save() failed: {e}")

# Refresh from database
print(f"\n4. VERIFY SAVE:")
try:
    warden.refresh_from_db()
    print(f"   [OK] refresh_from_db() executed")
    print(f"   Data after refresh: {warden.full_name}")
    
    if warden.full_name == test_name:
        print(f"   [SUCCESS] Update was saved to database!")
    else:
        print(f"   [ERROR] Update was NOT saved! Still shows: {warden.full_name}")
except Exception as e:
    print(f"   [ERROR] refresh_from_db() failed: {e}")

# Revert
print(f"\n5. REVERTING CHANGES:")
warden.full_name = original_name
warden.save()
print(f"   [OK] Original value restored")

# Check database file
print(f"\n6. DATABASE FILE INFO:")
db_path = r'c:\Users\febin\OneDrive\Desktop\HostelMs\db.sqlite3'
import os
if os.path.exists(db_path):
    file_size = os.path.getsize(db_path)
    file_perms = oct(os.stat(db_path).st_mode)[-3:]
    print(f"   File: {db_path}")
    print(f"   Size: {file_size} bytes")
    print(f"   Permissions: {file_perms}")
else:
    print(f"   [ERROR] Database file not found!")

print("\n" + "=" * 70)
print("END OF DIAGNOSTIC TEST")
print("=" * 70)
