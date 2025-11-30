# Generated migration to assign Province for existing District rows.
from django.db import migrations


def forwards(apps, schema_editor):
    Province = apps.get_model('users', 'Province')
    District = apps.get_model('users', 'District')

    # Map district name -> province name. Fill this dictionary with the
    # authoritative mapping. Example:
    # DISTRICT_TO_PROVINCE = {
    #     'Kathmandu': 'Bagmati',
    #     'Lalitpur': 'Bagmati',
    # }
    DISTRICT_TO_PROVINCE = {
        # TODO: populate mapping for all 77 districts
    }

    if not DISTRICT_TO_PROVINCE:
        # Nothing to do until mapping is provided
        return

    for district_name, province_name in DISTRICT_TO_PROVINCE.items():
        try:
            district = District.objects.filter(name__iexact=district_name).first()
            if not district:
                # try trimming whitespace or simple normalization
                district = District.objects.filter(name__iexact=district_name.strip()).first()
            if not district:
                # unknown district name; skip
                continue

            province, _ = Province.objects.get_or_create(name=province_name)
            if district.province_id != province.id:
                district.province = province
                district.save()
        except Exception:
            # Be resilient in migrations; skip problematic entries
            continue


def backwards(apps, schema_editor):
    Province = apps.get_model('users', 'Province')
    District = apps.get_model('users', 'District')

    DISTRICT_TO_PROVINCE = {
        # When reversing, this will only clear province for districts listed here.
    }

    if not DISTRICT_TO_PROVINCE:
        # Nothing to do
        return

    for district_name in DISTRICT_TO_PROVINCE.keys():
        try:
            district = District.objects.filter(name__iexact=district_name).first()
            if district:
                district.province = None
                district.save()
        except Exception:
            continue


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0005_province_district'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
