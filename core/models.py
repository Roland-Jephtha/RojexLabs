from django.db import models

from .utils import compress_image


class Portfolio(models.Model):
    CATEGORY_CHOICES = [
        ('website',   'Website'),
        ('ecommerce', 'E-Commerce'),
        ('app',       'Mobile App'),
        ('software',  'Custom Software'),
    ]

    title       = models.CharField(max_length=200)
    description = models.TextField()
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    industry    = models.CharField(max_length=100)
    emoji       = models.CharField(max_length=10, default='💻')
    gradient_a  = models.CharField(max_length=40, default='rgba(37,99,235,0.18)')
    gradient_b  = models.CharField(max_length=40, default='rgba(0,200,150,0.10)')
    image       = models.ImageField(upload_to='portfolio/', blank=True, null=True,
                                    help_text='Card thumbnail — leave blank to use emoji+gradient')
    tech_tags   = models.JSONField(default=list, help_text='List of {"name","color","bg"} objects')
    live_url    = models.URLField(blank=True)
    is_live     = models.BooleanField(default=True)
    featured    = models.BooleanField(default=False)
    order       = models.PositiveIntegerField(default=0)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Portfolio Project'

    def save(self, *args, **kwargs):
        if self.image:
            # Only compress when a new file is being uploaded (not a saved path string)
            if hasattr(self.image, 'file') and hasattr(self.image.file, 'read'):
                try:
                    old_name = Portfolio.objects.get(pk=self.pk).image.name if self.pk else None
                except Portfolio.DoesNotExist:
                    old_name = None
                if getattr(self.image, 'name', None) != old_name:
                    self.image = compress_image(self.image)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def badge_label(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)

    @property
    def category_icon(self):
        icons = {
            'website':   'layout',
            'ecommerce': 'cart',
            'app':       'smartphone',
            'software':  'cpu',
        }
        return icons.get(self.category, 'layout')

    @property
    def badge_style(self):
        styles = {
            'website':   'background:rgba(37,99,235,0.15);color:#60A5FA;',
            'ecommerce': 'background:rgba(0,200,150,0.15);color:#00C896;',
            'app':       'background:rgba(139,92,246,0.15);color:#A78BFA;',
            'software':  'background:rgba(20,184,166,0.15);color:#2DD4BF;',
        }
        return styles.get(self.category, '')


class PricingPlan(models.Model):
    CTA_STYLE = [('primary', 'Primary'), ('secondary', 'Secondary')]

    name          = models.CharField(max_length=100)
    name_color    = models.CharField(max_length=60, default='var(--t3)')
    price_main    = models.CharField(max_length=30, help_text='e.g. $1 or Custom')
    price_suffix  = models.CharField(max_length=10, blank=True, help_text='e.g. k (leave blank for Custom)')
    price_note    = models.CharField(max_length=200)
    badge_label   = models.CharField(max_length=100)
    badge_color   = models.CharField(max_length=60, default='var(--green)')
    badge_bg      = models.CharField(max_length=100, default='rgba(0,200,150,0.1)')
    badge_border  = models.CharField(max_length=100, default='rgba(0,200,150,0.2)')
    is_featured   = models.BooleanField(default=False, help_text='Shows MOST POPULAR banner')
    cta_label     = models.CharField(max_length=100, default='Get Started →')
    cta_param     = models.CharField(max_length=50, help_text='URL param for contact page, e.g. starter')
    cta_style     = models.CharField(max_length=10, choices=CTA_STYLE, default='secondary')
    features      = models.JSONField(default=list, help_text='List of {"text":"...", "included":true/false}')
    delivery_note = models.CharField(max_length=200, blank=True)
    order         = models.PositiveIntegerField(default=0)
    is_live       = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Pricing Plan'

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    RATING_CHOICES = [(i, '★' * i) for i in range(1, 6)]

    name      = models.CharField(max_length=120)
    role      = models.CharField(max_length=150, help_text='e.g. CEO, PremierFinance Ltd')
    quote     = models.TextField()
    rating    = models.PositiveSmallIntegerField(default=5, choices=RATING_CHOICES)
    initials  = models.CharField(max_length=3, help_text='2–3 letters shown in avatar circle')
    avatar_bg = models.CharField(max_length=200,
                                 default='linear-gradient(135deg,#2563EB,#00C896)',
                                 help_text='CSS gradient for avatar background')
    is_live   = models.BooleanField(default=True)
    order     = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = 'Testimonial'

    def __str__(self):
        return f'{self.name} — {self.role}'

    @property
    def stars(self):
        return '★' * self.rating


class ContactSubmission(models.Model):
    first_name    = models.CharField(max_length=100)
    last_name     = models.CharField(max_length=100)
    email         = models.EmailField()
    phone         = models.CharField(max_length=20, blank=True)
    company       = models.CharField(max_length=200, blank=True)
    service       = models.CharField(max_length=100, blank=True)
    budget        = models.CharField(max_length=100, blank=True)
    message       = models.TextField()
    telegram_sent = models.BooleanField(default=False)
    submitted_at  = models.DateTimeField(auto_now_add=True)
    ip_address    = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'

    def __str__(self):
        return f'{self.first_name} {self.last_name} — {self.email} ({self.submitted_at:%Y-%m-%d})'
