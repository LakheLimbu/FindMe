def save_github_username(strategy, details, user=None, response=None, *args, **kwargs):
    """Pipeline function to save GitHub username to user.github_username.

    `response` is the raw GitHub API response and should contain 'login'.
    This runs after the social-auth pipeline populates/associates the user.
    """
    if not user or not response:
        return
    github_login = response.get('login') or details.get('username')
    if github_login:
        # Only set when missing or different
        try:
            if getattr(user, 'github_username', None) != github_login:
                user.github_username = github_login
                user.save()
        except Exception:
            # avoid breaking the pipeline on save errors
            pass
