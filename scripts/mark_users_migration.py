import os
import sys
import django

# Ensure project root is on sys.path so Django settings module is importable
ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'findme_project.settings')
django.setup()

from django.db.migrations.recorder import MigrationRecorder

Migration = MigrationRecorder.Migration

if Migration.objects.filter(app='users', name='0001_initial').exists():
    print('users.0001_initial already recorded')
else:
    Migration.objects.create(app='users', name='0001_initial')
    print('Inserted users.0001_initial into django_migrations')
