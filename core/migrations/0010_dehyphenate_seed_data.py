from django.db import migrations


def dehyphenate(apps, schema_editor):
    Portfolio = apps.get_model('core', 'Portfolio')
    Testimonial = apps.get_model('core', 'Testimonial')

    portfolio_fixes = {
        4: 'A comprehensive school management portal for secondary schools. Parents track performance, teachers manage assignments, and admins handle admissions, all in one dashboard.',
        9: 'An all-in-one HR and payroll platform. Automates monthly payroll runs, handles payroll tax compliance, manages leave requests, and generates statutory filings.',
    }
    for pk, description in portfolio_fixes.items():
        Portfolio.objects.filter(pk=pk).update(description=description)

    testimonial_fixes = {
        1: 'ROJEX Labs built our company website in just 3 weeks. The quality blew us away, our enquiries tripled in the first month.',
        3: 'The patient portal transformed how we operate. Patients book, access records, and communicate with doctors, all in one place.',
    }
    for pk, quote in testimonial_fixes.items():
        Testimonial.objects.filter(pk=pk).update(quote=quote)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0009_globalize_seed_data'),
    ]

    operations = [
        migrations.RunPython(dehyphenate, noop),
    ]
