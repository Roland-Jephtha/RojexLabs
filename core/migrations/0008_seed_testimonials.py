from django.db import migrations


TESTIMONIALS = [
    {
        'order': 1,
        'name': 'Adebayo Chukwuemeka',
        'role': 'CEO, PremierFinance Ltd',
        'quote': 'ROJEX Labs built our company website in just 3 weeks. The quality blew us away — our enquiries tripled in the first month.',
        'rating': 5,
        'initials': 'AC',
        'avatar_bg': 'linear-gradient(135deg,#2563EB,#00C896)',
        'is_live': True,
    },
    {
        'order': 2,
        'name': 'Fatima Okonkwo',
        'role': 'Founder, StyleHouse Fashion',
        'quote': 'Delivered a beautiful e-commerce store in record time. Our online sales are now 40% of total revenue. Incredible team.',
        'rating': 5,
        'initials': 'FO',
        'avatar_bg': 'linear-gradient(135deg,#00C896,#2563EB)',
        'is_live': True,
    },
    {
        'order': 3,
        'name': 'Dr. Ngozi Adeleke',
        'role': 'Medical Director, MediCare Plus',
        'quote': 'The patient portal transformed how we operate. Patients book, access records, and communicate with doctors — all in one place.',
        'rating': 5,
        'initials': 'DA',
        'avatar_bg': 'linear-gradient(135deg,#8B5CF6,#2563EB)',
        'is_live': True,
    },
]


def seed(apps, schema_editor):
    Testimonial = apps.get_model('core', 'Testimonial')
    for t in TESTIMONIALS:
        Testimonial.objects.create(**t)


def unseed(apps, schema_editor):
    apps.get_model('core', 'Testimonial').objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0007_testimonial')]

    operations = [migrations.RunPython(seed, unseed)]
