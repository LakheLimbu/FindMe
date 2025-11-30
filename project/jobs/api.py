import os
import hmac
import hashlib
import json
from django.http import JsonResponse, HttpResponseForbidden, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.views.decorators.cache import cache_page
from .github_client import list_user_repos, recent_activity
from users.models import User
from django.core.cache import cache
try:
    from .tasks import sync_github_for_username
except Exception:
    sync_github_for_username = None


def profile_api(request, pk):
    """Return basic profile info for a user as JSON."""
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return JsonResponse({'error': 'not found'}, status=404)
    data = {
        'id': user.pk,
        'email': user.email,
        'full_name': user.full_name,
        'role': user.role,
        'github_username': user.github_username,
        'date_joined': user.date_joined.isoformat(),
    }
    return JsonResponse(data)


@cache_page(60 * 5)
def github_repos_api(request, username):
    """Return public repos and recent activity for a GitHub username as JSON.

    Uses server-side cache for 5 minutes.
    """
    # Try cache first
    cached = cache.get(f'github:{username}:data')
    if cached:
        return JsonResponse(cached)
    # If Celery is available, trigger an async sync and return a 202
    if sync_github_for_username is not None:
        sync_github_for_username.delay(username)
        return JsonResponse({'status': 'syncing'}, status=202)
    # Fallback: fetch synchronously
    try:
        repos = list_user_repos(username, max_repos=50)
        activity = recent_activity(username, max_events=50)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
    data = {'repos': repos, 'activity': activity}
    cache.set(f'github:{username}:data', data, timeout=60 * 5)
    return JsonResponse(data)


@csrf_exempt
def github_webhook(request):
    """Simple GitHub webhook endpoint that verifies HMAC signature and echoes event.

    Set `GITHUB_WEBHOOK_SECRET` environment variable to verify signatures.
    This scaffold only logs and returns a 200; implement processing as needed.
    """
    secret = os.environ.get('GITHUB_WEBHOOK_SECRET') or getattr(settings, 'GITHUB_WEBHOOK_SECRET', None)
    if secret is None:
        return HttpResponseForbidden('Webhook secret not configured')

    signature = request.headers.get('X-Hub-Signature-256')
    if signature is None:
        return HttpResponseForbidden('Signature missing')

    body = request.body
    mac = hmac.new(secret.encode('utf-8'), msg=body, digestmod=hashlib.sha256)
    expected = 'sha256=' + mac.hexdigest()
    if not hmac.compare_digest(expected, signature):
        return HttpResponseForbidden('Invalid signature')

    # Basic processing: parse the JSON and return event type
    try:
        payload = json.loads(body.decode('utf-8'))
    except Exception:
        payload = {}

    event = request.headers.get('X-GitHub-Event', 'unknown')
    # Only enqueue for events that indicate repository activity
    relevant = ('push', 'pull_request', 'issues', 'issue_comment', 'release')
    enqueued = False
    if event in relevant and sync_github_for_username is not None:
        # attempt to find a GitHub username to sync from payload
        username = None
        # repository owner
        repo = payload.get('repository') if isinstance(payload, dict) else None
        if repo:
            owner = repo.get('owner') or {}
            username = owner.get('login') or owner.get('name')
        # fallback to sender
        if not username:
            sender = payload.get('sender') or {}
            username = sender.get('login')
        if username:
            try:
                sync_github_for_username.delay(username)
                enqueued = True
            except Exception:
                enqueued = False

    summary = str(payload)[:500]
    return JsonResponse({'status': 'received', 'event': event, 'enqueued': enqueued, 'payload_summary': summary})
