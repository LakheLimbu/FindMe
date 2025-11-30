from django.db import migrations, models


class Migration(migrations.Migration):

    initial = False

    dependencies = [
        ('users', '0009_fix_province_variants'),
    ]

    operations = [
        migrations.CreateModel(
            name='Municipality',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150)),
                ('district', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='municipalities', to='users.district')),
            ],
            options={
                'unique_together': {('name', 'district')},
            },
        ),
    ]
