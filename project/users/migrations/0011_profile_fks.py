from django.db import migrations, models


def forwards(apps, schema_editor):
    Profile = apps.get_model('users', 'Profile')
    District = apps.get_model('users', 'District')
    Municipality = apps.get_model('users', 'Municipality')

    # Add new fields were created by separate AddField operations in this migration.
    # We'll copy existing text values into FK fields where we can match.
    for profile in Profile.objects.all():
        try:
            # match district by name (case-insensitive)
            old_district = getattr(profile, 'district', None)
            if old_district:
                d = District.objects.filter(name__iexact=str(old_district)).first()
                if d:
                    # assign to the new FK field
                    profile.district_new = d

            old_muni = getattr(profile, 'municipality', None)
            if old_muni and getattr(profile, 'district_new', None):
                m = Municipality.objects.filter(name__iexact=str(old_muni), district=profile.district_new).first()
                if m:
                    profile.municipality_new = m

            # save will update the new FK columns
            profile.save()
        except Exception:
            continue


def backwards(apps, schema_editor):
    # Reversing: copy FK names back to text fields if needed (noop here)
    return


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0010_create_municipality'),
    ]

    operations = [
        # Add new FK fields (null=True) to Profile
        migrations.AddField(
            model_name='profile',
            name='district_new',
            field=models.ForeignKey(null=True, blank=True, on_delete=models.deletion.SET_NULL, related_name='profiles_new', to='users.district'),
        ),
        migrations.AddField(
            model_name='profile',
            name='municipality_new',
            field=models.ForeignKey(null=True, blank=True, on_delete=models.deletion.SET_NULL, related_name='profiles_municipality_new', to='users.municipality'),
        ),
        migrations.RunPython(forwards, backwards),
        # Remove old text fields
        migrations.RemoveField(model_name='profile', name='district'),
        migrations.RemoveField(model_name='profile', name='municipality'),
        # Rename new fields to the original names
        migrations.RenameField(model_name='profile', old_name='district_new', new_name='district'),
        migrations.RenameField(model_name='profile', old_name='municipality_new', new_name='municipality'),
    ]
