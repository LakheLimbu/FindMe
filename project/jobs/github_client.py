import os
from datetime import datetime

try:
    from github import Github
except Exception:
    Github = None


def get_github_client():
    """Return a PyGithub Github client if available.

    Uses `GITHUB_TOKEN` from environment if present (recommended). If not,
    returns an unauthenticated client (rate-limited).
    """
    if Github is None:
        raise RuntimeError("PyGithub is not installed. Install with `pip install PyGithub`.")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return Github(token)
    return Github()


def list_user_repos(username, max_repos=20):
    gh = get_github_client()
    user = gh.get_user(username)
    repos = []
    for r in user.get_repos()[:max_repos]:
        repos.append({
            "name": r.name,
            "url": r.html_url,
            "description": r.description,
            "language": r.language,
            "stargazers_count": r.stargazers_count,
            "forks_count": r.forks_count,
            "updated_at": r.updated_at,
        })
    return repos


def recent_activity(username, max_events=20):
    """Return recent public events for a user (type, repo, created_at).

    This uses the public events endpoint and is intended for lightweight activity
    summaries (pushes, PRs, issues, etc.).
    """
    gh = get_github_client()
    user = gh.get_user(username)
    events = []
    try:
        for e in user.get_events()[:max_events]:
            events.append({
                "type": e.type,
                "repo": getattr(e.repo, "name", None),
                "created_at": getattr(e, "created_at", None) or datetime.utcnow(),
                "payload": str(getattr(e, "payload", {}))[:400],
            })
    except Exception:
        # Some users or rate limits may block event access; return empty list on error
        return []
    return events
