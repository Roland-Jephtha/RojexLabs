from django.db import migrations


PROJECTS = [
    {
        'order': 1, 'title': 'SwiftPay Nigeria', 'category': 'software',
        'industry': 'Finance & Fintech', 'emoji': '🏦',
        'gradient_a': 'rgba(37,99,235,0.18)', 'gradient_b': 'rgba(0,200,150,0.10)',
        'description': 'A secure, real-time payment processing platform built for Nigerian SMEs, featuring multi-bank integration, automated reconciliation, and a merchant dashboard with live analytics.',
        'tech_tags': [
            {'name': 'Django', 'color': '#44B78B', 'bg': 'rgba(68,183,139,0.12)'},
            {'name': 'React', 'color': '#61DAFB', 'bg': 'rgba(97,218,251,0.12)'},
            {'name': 'PostgreSQL', 'color': '#336791', 'bg': 'rgba(51,103,145,0.12)'},
            {'name': 'Paystack API', 'color': '#00C3F7', 'bg': 'rgba(0,195,247,0.12)'},
        ],
        'is_live': True, 'featured': True, 'live_url': '',
    },
    {
        'order': 2, 'title': 'MedVault EHR', 'category': 'software',
        'industry': 'Healthcare', 'emoji': '🏥',
        'gradient_a': 'rgba(139,92,246,0.18)', 'gradient_b': 'rgba(37,99,235,0.10)',
        'description': 'Electronic Health Records system for Nigerian clinics and hospitals. Handles patient history, prescriptions, lab results, and appointment scheduling with role-based access control.',
        'tech_tags': [
            {'name': 'Python', 'color': '#FFD43B', 'bg': 'rgba(255,212,59,0.12)'},
            {'name': 'Vue.js', 'color': '#4FC08D', 'bg': 'rgba(79,192,141,0.12)'},
            {'name': 'SQLite', 'color': '#003B57', 'bg': 'rgba(0,59,87,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 3, 'title': 'MarketHub Lagos', 'category': 'ecommerce',
        'industry': 'E-Commerce & Retail', 'emoji': '🛒',
        'gradient_a': 'rgba(0,200,150,0.18)', 'gradient_b': 'rgba(20,184,166,0.10)',
        'description': 'A multi-vendor marketplace connecting Lagos artisans and retailers with customers nationwide. Features vendor onboarding, inventory management, and integrated delivery tracking.',
        'tech_tags': [
            {'name': 'Next.js', 'color': '#FFFFFF', 'bg': 'rgba(255,255,255,0.10)'},
            {'name': 'Stripe', 'color': '#635BFF', 'bg': 'rgba(99,91,255,0.12)'},
            {'name': 'MongoDB', 'color': '#4DB33D', 'bg': 'rgba(77,179,61,0.12)'},
        ],
        'is_live': True, 'featured': True, 'live_url': '',
    },
    {
        'order': 4, 'title': 'EduTrack School Portal', 'category': 'website',
        'industry': 'Education', 'emoji': '🎓',
        'gradient_a': 'rgba(245,158,11,0.18)', 'gradient_b': 'rgba(239,68,68,0.10)',
        'description': 'A comprehensive school management portal for Nigerian secondary schools. Parents track performance, teachers manage assignments, and admins handle admissions — all in one dashboard.',
        'tech_tags': [
            {'name': 'Django', 'color': '#44B78B', 'bg': 'rgba(68,183,139,0.12)'},
            {'name': 'Tailwind CSS', 'color': '#38BDF8', 'bg': 'rgba(56,189,248,0.12)'},
            {'name': 'HTMX', 'color': '#FF6B35', 'bg': 'rgba(255,107,53,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 5, 'title': 'RideEasy Logistics', 'category': 'app',
        'industry': 'Logistics & Transport', 'emoji': '🚚',
        'gradient_a': 'rgba(20,184,166,0.18)', 'gradient_b': 'rgba(139,92,246,0.10)',
        'description': 'A last-mile delivery app for Lagos state, matching businesses with verified dispatch riders. Features real-time GPS tracking, proof-of-delivery photos, and automated invoicing.',
        'tech_tags': [
            {'name': 'React Native', 'color': '#61DAFB', 'bg': 'rgba(97,218,251,0.12)'},
            {'name': 'Node.js', 'color': '#68A063', 'bg': 'rgba(104,160,99,0.12)'},
            {'name': 'Google Maps API', 'color': '#4285F4', 'bg': 'rgba(66,133,244,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 6, 'title': 'PropList Realty', 'category': 'website',
        'industry': 'Real Estate', 'emoji': '🏠',
        'gradient_a': 'rgba(239,68,68,0.18)', 'gradient_b': 'rgba(245,158,11,0.10)',
        'description': 'Modern property listing platform for Nigerian real estate agents, featuring advanced search filters, virtual tour embeds, WhatsApp inquiry buttons, and agent profile pages.',
        'tech_tags': [
            {'name': 'WordPress', 'color': '#21759B', 'bg': 'rgba(33,117,155,0.12)'},
            {'name': 'PHP', 'color': '#8892BF', 'bg': 'rgba(136,146,191,0.12)'},
            {'name': 'MySQL', 'color': '#00758F', 'bg': 'rgba(0,117,143,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 7, 'title': 'FarmConnect Agro', 'category': 'software',
        'industry': 'Agriculture', 'emoji': '🌾',
        'gradient_a': 'rgba(68,183,139,0.18)', 'gradient_b': 'rgba(37,99,235,0.10)',
        'description': 'A supply-chain management tool connecting smallholder farmers in Ogun State to food-processing companies. Handles purchase orders, weighbridge integration, and payment scheduling.',
        'tech_tags': [
            {'name': 'Python', 'color': '#FFD43B', 'bg': 'rgba(255,212,59,0.12)'},
            {'name': 'FastAPI', 'color': '#009688', 'bg': 'rgba(0,150,136,0.12)'},
            {'name': 'React', 'color': '#61DAFB', 'bg': 'rgba(97,218,251,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 8, 'title': 'HotelSuite Booking', 'category': 'ecommerce',
        'industry': 'Hospitality & Travel', 'emoji': '🏨',
        'gradient_a': 'rgba(99,91,255,0.18)', 'gradient_b': 'rgba(139,92,246,0.10)',
        'description': 'A full-featured hotel booking engine for boutique hotels across Nigeria, with room availability calendar, dynamic pricing, Paystack checkout, and a housekeeping management panel.',
        'tech_tags': [
            {'name': 'Laravel', 'color': '#FF2D20', 'bg': 'rgba(255,45,32,0.12)'},
            {'name': 'Vue.js', 'color': '#4FC08D', 'bg': 'rgba(79,192,141,0.12)'},
            {'name': 'Paystack', 'color': '#00C3F7', 'bg': 'rgba(0,195,247,0.12)'},
        ],
        'is_live': True, 'featured': False, 'live_url': '',
    },
    {
        'order': 9, 'title': 'SecureVault HR', 'category': 'software',
        'industry': 'Human Resources', 'emoji': '👔',
        'gradient_a': 'rgba(37,99,235,0.18)', 'gradient_b': 'rgba(99,91,255,0.10)',
        'description': 'An all-in-one HR and payroll platform for Nigerian companies — automates monthly payroll runs, handles PAYE tax remittance, manages leave requests, and generates NSITF/PENCOM reports.',
        'tech_tags': [
            {'name': 'Django', 'color': '#44B78B', 'bg': 'rgba(68,183,139,0.12)'},
            {'name': 'Celery', 'color': '#37B24D', 'bg': 'rgba(55,178,77,0.12)'},
            {'name': 'Redis', 'color': '#FF4444', 'bg': 'rgba(255,68,68,0.12)'},
            {'name': 'PostgreSQL', 'color': '#336791', 'bg': 'rgba(51,103,145,0.12)'},
        ],
        'is_live': True, 'featured': True, 'live_url': '',
    },
]


def seed(apps, schema_editor):
    Portfolio = apps.get_model('core', 'Portfolio')
    for p in PROJECTS:
        Portfolio.objects.create(**p)


def unseed(apps, schema_editor):
    Portfolio = apps.get_model('core', 'Portfolio')
    Portfolio.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
