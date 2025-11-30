#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'findme_project.settings')
django.setup()

from project.users.models import User

# Create test employer
try:
    employer = User.objects.create_user(
        email='employer@test.com',
        password='testpass123',
        full_name='Test Employer',
        role='employer'
    )
    print(f"✓ Created employer: {employer.email}, role={employer.role}, id={employer.id}")
except Exception as e:
    # If user already exists, fetch it
    try:
        employer = User.objects.get(email='employer@test.com')
        print(f"✓ Employer already exists: {employer.email}, role={employer.role}, id={employer.id}")
    except:
        print(f"✗ Error: {e}")
        sys.exit(1)
