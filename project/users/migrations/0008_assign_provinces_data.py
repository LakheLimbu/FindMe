"""Data migration: populate Province assignments for Districts.

This migration is intentionally separate from the earlier placeholder migration so
that you can edit the mapping here and then run `python manage.py migrate` to
apply it without unapplying previous migrations.

Fill the `DISTRICT_TO_PROVINCE` dict with the authoritative mapping (77 entries).
Example:
    DISTRICT_TO_PROVINCE = {
        'Kathmandu': 'Bagmati',
        'Lalitpur': 'Bagmati',
        ...
    }

After you populate the mapping, run:

```
python manage.py migrate
```

If you prefer, send me the mapping and I can populate it for you.
"""

from django.db import migrations


def forwards(apps, schema_editor):
    Province = apps.get_model('users', 'Province')
    District = apps.get_model('users', 'District')

    # Populate this mapping with district -> province
    DISTRICT_TO_PROVINCE = {
        # Koshi Province (14)
        'Taplejung': 'Koshi',
        'Panchthar': 'Koshi',
        'Ilam': 'Koshi',
        'Jhapa': 'Koshi',
        'Tehrathum': 'Koshi',
        'Sankhuwasabha': 'Koshi',
        'Solukhumbu': 'Koshi',
        'Okhaldhunga': 'Koshi',
        'Bhojpur': 'Koshi',
        'Dhankuta': 'Koshi',
        'Sunsari': 'Koshi',
        'Morang': 'Koshi',
        'Khotang': 'Koshi',
        'Udayapur': 'Koshi',

        # Madhesh Province (8)
        'Parsa': 'Madhesh',
        'Bara': 'Madhesh',
        'Rautahat': 'Madhesh',
        'Sarlahi': 'Madhesh',
        'Dhanusha': 'Madhesh',
        'Siraha': 'Madhesh',
        'Mahottari': 'Madhesh',
        'Saptari': 'Madhesh',

        # Bagmati Province (13)
        'Dolakha': 'Bagmati',
        'Ramechhap': 'Bagmati',
        'Sindhuli': 'Bagmati',
        'Sindhupalchok': 'Bagmati',
        'Kavrepalanchok': 'Bagmati',
        'Kathmandu': 'Bagmati',
        'Lalitpur': 'Bagmati',
        'Bhaktapur': 'Bagmati',
        'Rasuwa': 'Bagmati',
        'Nuwakot': 'Bagmati',
        'Makwanpur': 'Bagmati',
        'Dhading': 'Bagmati',
        'Chitwan': 'Bagmati',

        # Gandaki Province (11)
        'Baglung': 'Gandaki',
        'Gorkha': 'Gandaki',
        'Kaski': 'Gandaki',
        'Lamjung': 'Gandaki',
        'Manang': 'Gandaki',
        'Mustang': 'Gandaki',
        'Myagdi': 'Gandaki',
        'Nawalpur': 'Gandaki',
        'Parbat': 'Gandaki',
        'Syangja': 'Gandaki',
        'Tanahun': 'Gandaki',

        # Lumbini Province (12)
        'Parasi': 'Lumbini',
        'Palpa': 'Lumbini',
        'Gulmi': 'Lumbini',
        'Arghakhanchi': 'Lumbini',
        'Rupandehi': 'Lumbini',
        'Kapilvastu': 'Lumbini',
        'Pyuthan': 'Lumbini',
        'Eastern Rukum': 'Lumbini',
        'Rolpa': 'Lumbini',
        'Dang': 'Lumbini',
        'Banke': 'Lumbini',
        'Bardiya': 'Lumbini',

        # Karnali Province (10)
        'Dolpa': 'Karnali',
        'Mugu': 'Karnali',
        'Humla': 'Karnali',
        'Jumla': 'Karnali',
        'Kalikot': 'Karnali',
        'Dailekh': 'Karnali',
        'Jajarkot': 'Karnali',
        'Western Rukum': 'Karnali',
        'Surkhet': 'Karnali',
        'Salyan': 'Karnali',

        # Sudurpashchim Province (9)
        'Bajura': 'Sudurpashchim',
        'Achham': 'Sudurpashchim',
        'Bajhang': 'Sudurpashchim',
        'Darchula': 'Sudurpashchim',
        'Baitadi': 'Sudurpashchim',
        'Dadeldhura': 'Sudurpashchim',
        'Doti': 'Sudurpashchim',
        'Kanchanpur': 'Sudurpashchim',
        'Kailali': 'Sudurpashchim',
    }

    if not DISTRICT_TO_PROVINCE:
        return

    for district_name, province_name in DISTRICT_TO_PROVINCE.items():
        district = District.objects.filter(name__iexact=district_name).first()
        if not district:
            continue
        province, _ = Province.objects.get_or_create(name=province_name)
        if district.province_id != province.id:
            district.province = province
            district.save()


def backwards(apps, schema_editor):
    District = apps.get_model('users', 'District')
    DISTRICT_TO_PROVINCE = {
        # When reversing, this will only clear the province for listed districts.
    }
    if not DISTRICT_TO_PROVINCE:
        return
    for district_name in DISTRICT_TO_PROVINCE.keys():
        district = District.objects.filter(name__iexact=district_name).first()
        if district:
            district.province = None
            district.save()


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0007_merge_0004_load_nepal_districts_0006_assign_provinces'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
