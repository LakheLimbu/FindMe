from django.db import migrations


def forwards(apps, schema_editor):
    Province = apps.get_model('users', 'Province')
    District = apps.get_model('users', 'District')

    # tolerant mapping for known name variants / legacy names
    VARIANT_TO_PROVINCE = {
        # spelling variants
        'Terhathum': 'Koshi',
        'Tehrathum': 'Koshi',

        # Nawalparasi was split — map legacy name to Lumbini (Parasi)
        'Nawalparasi': 'Lumbini',

        # Rukum split: map common variants
        'Rukum East': 'Lumbini',
        'Rukum West': 'Karnali',
        'Eastern Rukum': 'Lumbini',
        'Western Rukum': 'Karnali',
    }

    for name, prov_name in VARIANT_TO_PROVINCE.items():
        try:
            # try exact case-insensitive match
            district = District.objects.filter(name__iexact=name).first()
            if not district:
                # try simple normalization
                district = District.objects.filter(name__iexact=name.strip()).first()
            if not district:
                continue

            province, _ = Province.objects.get_or_create(name=prov_name)
            district.province = province
            district.save()
        except Exception:
            # in migration be defensive; skip problematic entries
            continue


def backwards(apps, schema_editor):
    District = apps.get_model('users', 'District')
    VARIANT_NAMES = ['Terhathum', 'Tehrathum', 'Nawalparasi', 'Rukum East', 'Rukum West', 'Eastern Rukum', 'Western Rukum']
    for name in VARIANT_NAMES:
        try:
            district = District.objects.filter(name__iexact=name).first()
            if district:
                district.province = None
                district.save()
        except Exception:
            continue


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0008_assign_provinces_data'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
