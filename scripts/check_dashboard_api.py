import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','findme_project.settings')
import django
from django.test import Client
from users.models import User,Profile

c=Client()
user=User.objects.filter(email='test@test.com').first()
if not user:
    user=User.objects.create(email='test@test.com', full_name='Test User')
    user.set_password('password')
    user.save()
Profile.objects.get_or_create(user=user)
c.force_login(user)
resp=c.get('/dashboard/')
content=resp.content.decode()
print('status',resp.status_code)
print('/api/municipalities/ in page:', '/api/municipalities/' in content)
start=content.find('const apiUrl')
print(content[start:start+250] if start!=-1 else 'apiUrl not found')
