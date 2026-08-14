from django.db import migrations


PORTFOLIO_UPDATES = {
    1: {
        'title': 'SwiftPay',
        'description': 'A secure, real-time payment processing platform built for growing SMEs, featuring multi-bank integration, automated reconciliation, and a merchant dashboard with live analytics.',
        'tech_tags': [
            {'name': 'Django', 'color': '#44B78B', 'bg': 'rgba(68,183,139,0.12)'},
            {'name': 'React', 'color': '#61DAFB', 'bg': 'rgba(97,218,251,0.12)'},
            {'name': 'PostgreSQL', 'color': '#336791', 'bg': 'rgba(51,103,145,0.12)'},
            {'name': 'Stripe API', 'color': '#635BFF', 'bg': 'rgba(99,91,255,0.12)'},
        ],
    },
    2: {
        'description': 'Electronic Health Records system for clinics and hospitals. Handles patient history, prescriptions, lab results, and appointment scheduling with role-based access control.',
    },
    3: {
        'title': 'MarketHub',
        'description': 'A multi-vendor marketplace connecting independent artisans and retailers with customers nationwide. Features vendor onboarding, inventory management, and integrated delivery tracking.',
    },
    4: {
        'description': 'A comprehensive school management portal for secondary schools. Parents track performance, teachers manage assignments, and admins handle admissions — all in one dashboard.',
    },
    5: {
        'description': 'A last-mile delivery app matching businesses with verified dispatch riders. Features real-time GPS tracking, proof-of-delivery photos, and automated invoicing.',
    },
    6: {
        'description': 'Modern property listing platform for real estate agents, featuring advanced search filters, virtual tour embeds, WhatsApp inquiry buttons, and agent profile pages.',
    },
    7: {
        'description': 'A supply-chain management tool connecting smallholder farmers to food-processing companies. Handles purchase orders, weighbridge integration, and payment scheduling.',
    },
    8: {
        'description': 'A full-featured hotel booking engine for boutique hotels, with room availability calendar, dynamic pricing, secure checkout, and a housekeeping management panel.',
        'tech_tags': [
            {'name': 'Laravel', 'color': '#FF2D20', 'bg': 'rgba(255,45,32,0.12)'},
            {'name': 'Vue.js', 'color': '#4FC08D', 'bg': 'rgba(79,192,141,0.12)'},
            {'name': 'Stripe', 'color': '#635BFF', 'bg': 'rgba(99,91,255,0.12)'},
        ],
    },
    9: {
        'description': 'An all-in-one HR and payroll platform — automates monthly payroll runs, handles payroll tax compliance, manages leave requests, and generates statutory filings.',
    },
}

PRICING_UPDATES = {
    1: {
        'price_main': '$1',
        'price_suffix': 'k',
        'features': [
            {'text': 'Up to 5-page website',         'included': True},
            {'text': 'Mobile responsive design',      'included': True},
            {'text': 'SEO optimisation',              'included': True},
            {'text': 'Contact form',                  'included': True},
            {'text': 'WhatsApp integration',          'included': True},
            {'text': 'Google Maps integration',       'included': True},
            {'text': '30-day post-launch support',    'included': True},
            {'text': 'E-commerce functionality',      'included': False},
            {'text': 'CMS / content management',      'included': False},
            {'text': 'Custom web app features',       'included': False},
        ],
    },
    2: {
        'price_main': '$3',
        'price_suffix': 'k',
        'price_note': 'One-time + $150/month support',
        'features': [
            {'text': 'Up to 15-page website',                      'included': True},
            {'text': 'Premium UI/UX design',                        'included': True},
            {'text': 'CMS integration (manage content yourself)',    'included': True},
            {'text': 'E-commerce (up to 100 products)',             'included': True},
            {'text': 'Payment gateway integration',                 'included': True},
            {'text': 'Analytics dashboard',                         'included': True},
            {'text': 'Blog / news section',                         'included': True},
            {'text': 'Staff training (1 session)',                  'included': True},
            {'text': '90-day priority support',                     'included': True},
            {'text': 'Monthly performance reports',                 'included': True},
        ],
    },
    3: {
        'badge_label': 'For enterprises & large organisations',
    },
}


def globalize(apps, schema_editor):
    Portfolio = apps.get_model('core', 'Portfolio')
    for order, fields in PORTFOLIO_UPDATES.items():
        Portfolio.objects.filter(order=order).update(**fields)

    PricingPlan = apps.get_model('core', 'PricingPlan')
    for order, fields in PRICING_UPDATES.items():
        PricingPlan.objects.filter(order=order).update(**fields)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0008_seed_testimonials'),
    ]

    operations = [
        migrations.RunPython(globalize, noop),
    ]
