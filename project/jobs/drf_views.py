from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

from users.models import User
from .serializers import UserSerializer, GitHubRepoSerializer
from .github_client import list_user_repos, recent_activity


class ProfileDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    def get_object(self):
        # Allow access only to own profile or staff
        obj = super().get_object()
        if self.request.user.is_staff or obj.pk == self.request.user.pk:
            return obj
        from rest_framework.exceptions import PermissionDenied
        raise PermissionDenied('Not allowed to access this profile')


class GitHubReposAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    def get(self, request, username):
        try:
            repos = list_user_repos(username, max_repos=50)
            # reuse serializer for structure/validation
            serializer = GitHubRepoSerializer(repos, many=True)
            # include small activity summary
            activity = recent_activity(username, max_events=20)
            return Response({'repos': serializer.data, 'activity': activity})
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
