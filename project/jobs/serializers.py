from rest_framework import serializers
from users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'full_name', 'role', 'github_username', 'date_joined')


class GitHubRepoSerializer(serializers.Serializer):
    name = serializers.CharField()
    url = serializers.URLField()
    description = serializers.CharField(allow_blank=True, allow_null=True)
    language = serializers.CharField(allow_null=True)
    stargazers_count = serializers.IntegerField()
    forks_count = serializers.IntegerField()
    updated_at = serializers.DateTimeField()
