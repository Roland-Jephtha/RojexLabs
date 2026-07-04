from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_seed_portfolio'),
    ]

    operations = [
        migrations.CreateModel(
            name='PricingPlan',
            fields=[
                ('id',           models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('name',         models.CharField(max_length=100)),
                ('name_color',   models.CharField(default='var(--t3)', max_length=60)),
                ('price_main',   models.CharField(max_length=30, help_text='e.g. ₦150 or Custom')),
                ('price_suffix', models.CharField(blank=True, max_length=10, help_text='e.g. k (leave blank for Custom)')),
                ('price_note',   models.CharField(max_length=200)),
                ('badge_label',  models.CharField(max_length=100)),
                ('badge_color',  models.CharField(default='var(--green)', max_length=60)),
                ('badge_bg',     models.CharField(default='rgba(0,200,150,0.1)', max_length=100)),
                ('badge_border', models.CharField(default='rgba(0,200,150,0.2)', max_length=100)),
                ('is_featured',  models.BooleanField(default=False, help_text='Shows MOST POPULAR banner')),
                ('cta_label',    models.CharField(default='Get Started →', max_length=100)),
                ('cta_param',    models.CharField(max_length=50, help_text='URL param for contact page, e.g. starter')),
                ('cta_style',    models.CharField(choices=[('primary', 'Primary'), ('secondary', 'Secondary')], default='secondary', max_length=10)),
                ('features',     models.JSONField(default=list, help_text='List of {"text":"...", "included":true/false}')),
                ('delivery_note',models.CharField(blank=True, max_length=200)),
                ('order',        models.PositiveIntegerField(default=0)),
                ('is_live',      models.BooleanField(default=True)),
            ],
            options={'ordering': ['order'], 'verbose_name': 'Pricing Plan'},
        ),
    ]
