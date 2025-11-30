import os

# Allow the top-level `users` package to resolve submodules from the
# `project/users` directory so the management command and models placed
# there are importable as `users.*`.
ROOT = os.path.dirname(__file__)
ALT = os.path.normpath(os.path.join(ROOT, '..', 'project', 'users'))
if os.path.isdir(ALT) and ALT not in __path__:
	__path__.insert(0, ALT)
