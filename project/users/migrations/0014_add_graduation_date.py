from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0013_user_email_verified_at_user_is_email_verified_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='education',
            name='graduation_date',
            field=models.DateField(blank=True, null=True),
        ),
    ]
