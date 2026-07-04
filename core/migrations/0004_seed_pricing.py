from django.db import migrations


PLANS = [
    {
        'order': 1,
        'name': 'Starter',
        'name_color': 'var(--t3)',
        'price_main': '₦150',
        'price_suffix': 'k',
        'price_note': 'One-time payment',
        'badge_label': 'Best for new businesses',
        'badge_color': 'var(--green)',
        'badge_bg': 'rgba(0,200,150,0.1)',
        'badge_border': 'rgba(0,200,150,0.2)',
        'is_featured': False,
        'cta_label': 'Get Started →',
        'cta_param': 'starter',
        'cta_style': 'secondary',
        'delivery_note': 'Delivery in 2–3 weeks',
        'is_live': True,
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
    {
        'order': 2,
        'name': 'Business',
        'name_color': 'var(--blue-l)',
        'price_main': '₦400',
        'price_suffix': 'k',
        'price_note': 'One-time + ₦30k/month support',
        'badge_label': 'Best for growing businesses',
        'badge_color': 'var(--blue-l)',
        'badge_bg': 'rgba(37,99,235,0.12)',
        'badge_border': 'rgba(37,99,235,0.25)',
        'is_featured': True,
        'cta_label': 'Get Started →',
        'cta_param': 'business',
        'cta_style': 'primary',
        'delivery_note': 'Delivery in 4–6 weeks',
        'is_live': True,
        'features': [
            {'text': 'Up to 15-page website',                      'included': True},
            {'text': 'Premium UI/UX design',                        'included': True},
            {'text': 'CMS integration (manage content yourself)',    'included': True},
            {'text': 'E-commerce (up to 100 products)',             'included': True},
            {'text': 'Paystack / Flutterwave integration',          'included': True},
            {'text': 'Analytics dashboard',                         'included': True},
            {'text': 'Blog / news section',                         'included': True},
            {'text': 'Staff training (1 session)',                  'included': True},
            {'text': '90-day priority support',                     'included': True},
            {'text': 'Monthly performance reports',                 'included': True},
        ],
    },
    {
        'order': 3,
        'name': 'Enterprise',
        'name_color': 'var(--t3)',
        'price_main': 'Custom',
        'price_suffix': '',
        'price_note': 'Tailored to your exact needs',
        'badge_label': 'For corporates & government',
        'badge_color': '#A78BFA',
        'badge_bg': 'rgba(139,92,246,0.1)',
        'badge_border': 'rgba(139,92,246,0.2)',
        'is_featured': False,
        'cta_label': 'Request a Quote →',
        'cta_param': 'enterprise',
        'cta_style': 'secondary',
        'delivery_note': 'Timeline scoped per project',
        'is_live': True,
        'features': [
            {'text': 'Unlimited pages & features',          'included': True},
            {'text': 'Custom software development',         'included': True},
            {'text': 'AI & automation integration',         'included': True},
            {'text': 'Mobile app (iOS + Android)',          'included': True},
            {'text': 'REST & GraphQL API development',      'included': True},
            {'text': 'Cloud infrastructure setup',          'included': True},
            {'text': 'Multi-language / multi-currency',     'included': True},
            {'text': 'Dedicated project manager',           'included': True},
            {'text': '24/7 SLA-backed support',             'included': True},
            {'text': 'Security audit & compliance',         'included': True},
        ],
    },
]


def seed(apps, schema_editor):
    PricingPlan = apps.get_model('core', 'PricingPlan')
    for p in PLANS:
        PricingPlan.objects.create(**p)


def unseed(apps, schema_editor):
    PricingPlan = apps.get_model('core', 'PricingPlan')
    PricingPlan.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_pricingplan'),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
