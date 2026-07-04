from django.contrib import admin
from .models import Portfolio, PricingPlan, ContactSubmission, Testimonial

admin.site.site_header = 'ROJEX Labs'
admin.site.site_title  = 'ROJEX Labs Admin'
admin.site.index_title = 'Dashboard'


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display       = ['order', 'title', 'category', 'industry', 'is_live', 'featured']
    list_display_links = ['title']
    list_editable      = ['order', 'is_live', 'featured']
    list_filter        = ['category', 'is_live', 'featured']
    search_fields      = ['title', 'description', 'industry']
    ordering           = ['order']
    fieldsets = [
        (None, {'fields': ['title', 'description', 'category', 'industry', 'order', 'is_live', 'featured']}),
        ('Thumbnail', {'fields': ['image', 'emoji', 'gradient_a', 'gradient_b'],
                       'description': 'Upload an image to use as the card thumbnail. '
                                      'If left blank, the emoji + gradient is shown instead.'}),
        ('Links & Tags', {'fields': ['live_url', 'tech_tags']}),
    ]


@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display       = ['order', 'name', 'price_main', 'price_suffix', 'is_featured', 'cta_style', 'is_live']
    list_display_links = ['name']
    list_editable      = ['order', 'is_featured', 'is_live']
    ordering           = ['order']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display       = ['order', 'name', 'role', 'rating', 'is_live']
    list_display_links = ['name']
    list_editable      = ['order', 'rating', 'is_live']
    ordering           = ['order']


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display   = ['submitted_at', 'first_name', 'last_name', 'email', 'service', 'budget', 'telegram_sent']
    list_filter    = ['service', 'telegram_sent', 'submitted_at']
    search_fields  = ['email', 'first_name', 'last_name', 'company', 'message']
    readonly_fields = [
        'first_name', 'last_name', 'email', 'phone', 'company',
        'service', 'budget', 'message', 'telegram_sent', 'submitted_at', 'ip_address',
    ]
    ordering = ['-submitted_at']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
