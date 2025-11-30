from django.db import migrations


def load_districts(apps, schema_editor):
    Province = apps.get_model('users', 'Province')
    District = apps.get_model('users', 'District')

    # Create province placeholders (optional)
    provinces = [
        'Province No. 1', 'Province No. 2', 'Bagmati Province', 'Gandaki Province',
        'Lumbini Province', 'Karnali Province', 'Sudurpashchim Province'
    ]
    for pname in provinces:
        Province.objects.get_or_create(name=pname)

    # Full list of 77 districts (names only). Province association left null by default.
    districts = [
        'Bhojpur','Dhankuta','Ilam','Jhapa','Khotang','Morang','Panchthar','Sankhuwasabha','Solukhumbu','Sunsari',
        'Taplejung','Terhathum','Udayapur','Bara','Dhanusha','Mahottari','Parsa','Rautahat','Saptari','Siraha',
        'Bhaktapur','Chitwan','Dhading','Dolakha','Gorkha','Kathmandu','Kavrepalanchok','Lalitpur','Makwanpur','Nuwakot',
        'Ramechhap','Rasuwa','Sindhuli','Sindhupalchok','Baglung','Gorkha','Kaski','Lamjung','Manang','Mustang',
        'Myagdi','Nawalparasi','Parbat','Syangja','Tanahun','Arghakhanchi','Banke','Bardiya','Dang','Gulmi',
        'Kapilvastu','Nawalpur','Palpa','Pyuthan','Rolpa','Rukum East','Rukum West','Rupandehi','Achham','Baitadi',
        'Darchula','Dadeldhura','Bajhang','Bajura','Doti','Kailali','Kanchanpur','Humla','Jumla','Kalikot',
        'Mugu','Salyan','Surkhet','Dailekh','Dolpa','Eastern Rukum'
    ]

    for d in districts:
        District.objects.get_or_create(name=d)


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0005_province_district'),
    ]

    operations = [
        migrations.RunPython(load_districts),
    ]
