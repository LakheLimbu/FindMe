from django.core.management.base import BaseCommand
from django.core.cache import cache
from django.db.models import QuerySet
from users.models import User

try:
    from jobs.tasks import sync_github_for_username
except Exception:
    sync_github_for_username = None


class Command(BaseCommand):
    help = 'Enqueue or run GitHub re-sync for all users who have set a github_username'

    def add_arguments(self, parser):
        parser.add_argument('--sync', action='store_true', help='Run sync synchronously (blocking)')
        parser.add_argument('--limit', type=int, help='Limit number of users to process')

    def handle(self, *args, **options):
        qs = User.objects.exclude(github_username__isnull=True).exclude(github_username__exact='')
        if options.get('limit'):
            qs = qs[: options.get('limit')]
        total = qs.count() if isinstance(qs, QuerySet) else len(qs)
        self.stdout.write(f'Found {total} users with a github_username')

        for user in qs:
            username = user.github_username
            if not username:
                continue
            if options.get('sync') or sync_github_for_username is None:
                # fallback: perform synchronous fetch + cache
                try:
                    from jobs.github_client import list_user_repos, recent_activity
                    repos = list_user_repos(username, max_repos=100)
                    activity = recent_activity(username, max_events=100)
                    cache.set(f'github:{username}:data', {'repos': repos, 'activity': activity}, timeout=60 * 15)
                    self.stdout.write(self.style.SUCCESS(f'Synced (sync) {username}'))
                except Exception as e:
                    self.stderr.write(f'Error syncing {username}: {e}')
            else:
                try:
                    sync_github_for_username.delay(username)
                    self.stdout.write(self.style.SUCCESS(f'Enqueued {username}'))
                except Exception as e:
                    self.stderr.write(f'Error enqueueing {username}: {e}')
