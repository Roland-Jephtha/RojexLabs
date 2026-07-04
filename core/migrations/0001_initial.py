from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Portfolio',
            fields=[
                ('id',         models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('title',      models.CharField(max_length=200)),
                ('description',models.TextField()),
                ('category',   models.CharField(choices=[('website','Website'),('ecommerce','E-Commerce'),('app','Mobile App'),('software','Custom Software')], max_length=20)),
                ('industry',   models.CharField(max_length=100)),
                ('emoji',      models.CharField(default='💻', max_length=10)),
                ('gradient_a', models.CharField(default='rgba(37,99,235,0.18)', max_length=40)),
                ('gradient_b', models.CharField(default='rgba(0,200,150,0.10)', max_length=40)),
                ('tech_tags',  models.JSONField(default=list, help_text='List of {"name","color","bg"} objects')),
                ('live_url',   models.URLField(blank=True)),
                ('is_live',    models.BooleanField(default=True)),
                ('featured',   models.BooleanField(default=False)),
                ('order',      models.PositiveIntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['order', '-created_at'], 'verbose_name': 'Portfolio Project'},
        ),
        migrations.CreateModel(
            name='ContactSubmission',
            fields=[
                ('id',           models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('first_name',   models.CharField(max_length=100)),
                ('last_name',    models.CharField(max_length=100)),
                ('email',        models.EmailField()),
                ('phone',        models.CharField(blank=True, max_length=20)),
                ('company',      models.CharField(blank=True, max_length=200)),
                ('service',      models.CharField(blank=True, max_length=100)),
                ('budget',       models.CharField(blank=True, max_length=100)),
                ('message',      models.TextField()),
                ('telegram_sent',models.BooleanField(default=False)),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('ip_address',   models.GenericIPAddressField(blank=True, null=True)),
            ],
            options={'ordering': ['-submitted_at'], 'verbose_name': 'Contact Submission', 'verbose_name_plural': 'Contact Submissions'},
        ),
    ]
