from celery import shared_task
from django.core.cache import cache
from .github_client import list_user_repos, recent_activity


@shared_task(bind=True)
def sync_github_for_username(self, username):
    """Fetch GitHub repos and activity for `username` and cache the result.

    Cached structure:
      { 'repos': [...], 'activity': [...], 'cached_at': ISO8601 }
    """
    try:
        repos = list_user_repos(username, max_repos=100)
        activity = recent_activity(username, max_events=100)
        data = {'repos': repos, 'activity': activity}
        # store for 15 minutes
        cache.set(f'github:{username}:data', data, timeout=60 * 15)
        return {'status': 'ok', 'username': username}
    except Exception as exc:
        # Let the task fail so monitoring can pick it up
        raise
