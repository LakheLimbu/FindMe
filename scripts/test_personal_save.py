from django.test import Client
from users.models import User, Profile, Municipality, District

user = User.objects.filter(email='test@test.com').first()
if not user:
    user = User.objects.create(email='test@test.com', full_name='Test User')
    user.set_password('password')
    user.save()
# Ensure profile exists
Profile.objects.get_or_create(user=user)
client = Client()
client.force_login(user)
# pick an existing district
from users.models import District, Municipality

dist = District.objects.first()
muni = Municipality.objects.filter(district=dist).first() if dist else None

post_data = {
    'full_name': 'Updated Test User',
    'middle_name': 'M',
    'district': dist.id if dist else '',
    'municipality': muni.id if muni else '',
    'city': 'TestCity',
    'dob': '1990-01-01',
    'mobile': '+977-9810000000',
    'license': 'B',
    'vehicle': 'None',
    'industry': 'IT/Software',
    'job_type': 'Full-time',
    'gender': 'Other',
    'expected_salary': 'Negotiable',
    'objective': 'Testing save'
}

resp = client.post('/dashboard/', post_data, follow=True)
print('POST /dashboard/ status:', resp.status_code)
print('Redirect chain length:', len(resp.redirect_chain))

# reload user and profile
user.refresh_from_db()
prof = Profile.objects.get(user=user)
print('User full_name:', user.full_name)
print('Profile city:', prof.city)
print('Profile district id:', getattr(prof.district, 'id', None))
print('Profile municipality id:', getattr(prof.municipality, 'id', None))
print('Form errors (if any):')
try:
    # If the response contains the form, try to print errors from context
    if hasattr(resp, 'context') and resp.context and 'form' in resp.context:
        form = resp.context['form']
        print(form.errors)
except Exception:
    pass
