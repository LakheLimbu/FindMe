import os
import sys
from pathlib import Path
import django

# Ensure project root is on sys.path so `findme` settings package can be imported
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'findme.settings')
django.setup()
from jobs.github_client import list_user_repos, recent_activity

if __name__ == '__main__':
    try:
        repos = list_user_repos('torvalds', max_repos=3)
        print('Fetched repos:', [r['name'] for r in repos])
        acts = recent_activity('torvalds', max_events=3)
        print('Fetched activities:', [a['type'] for a in acts])
    except Exception as e:
        print('Error:', e)
