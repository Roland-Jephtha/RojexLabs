import json
import logging
import requests
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView

logger = logging.getLogger(__name__)

from .models import Portfolio, PricingPlan, ContactSubmission, Testimonial


class HomeView(TemplateView):
    template_name = 'index.html'


class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['testimonials'] = Testimonial.objects.filter(is_live=True)
        return ctx


class ServicesView(TemplateView):
    template_name = 'services.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['testimonials'] = Testimonial.objects.filter(is_live=True)
        return ctx


class PricingView(TemplateView):
    template_name = 'pricing.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['plans'] = PricingPlan.objects.filter(is_live=True)
        return ctx


class ContactView(TemplateView):
    template_name = 'contact.html'


class PortfolioView(TemplateView):
    template_name = 'portfolio.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cat = self.request.GET.get('cat', 'all')
        qs = Portfolio.objects.filter(is_live=True)
        if cat != 'all':
            qs = qs.filter(category=cat)
        ctx['projects']     = qs
        ctx['active_cat']   = cat
        ctx['testimonials'] = Testimonial.objects.filter(is_live=True)
        return ctx


def _send_telegram(sub):
    token    = settings.TG_TOKEN
    chat_id  = settings.TG_CHAT_ID
    topic_id = settings.TG_TOPIC_ID
    if not token or not chat_id:
        logger.warning('TG_TOKEN or TG_CHAT_ID not set — Telegram notification skipped')
        return False

    text = '\n'.join([
        '🚀 New Contact — ROJEX Labs Technologies',
        '',
        f'👤 Name: {sub.first_name} {sub.last_name}',
        f'📧 Email: {sub.email}',
        f'📞 Phone: {sub.phone or "Not provided"}',
        f'🏢 Company: {sub.company or "Not provided"}',
        f'🛠 Service: {sub.service or "Not specified"}',
        f'💰 Budget: {sub.budget or "Not specified"}',
        '',
        '💬 Message:',
        sub.message,
        '',
        '🌐 Source: Website Contact Form',
    ])

    payload = {'chat_id': chat_id, 'text': text}
    if topic_id:
        payload['message_thread_id'] = topic_id

    try:
        resp = requests.post(
            f'https://api.telegram.org/bot{token}/sendMessage',
            json=payload,
            timeout=10,
        )
        result = resp.json()
        if not result.get('ok'):
            logger.error('Telegram API error: %s', result)
        return result.get('ok', False)
    except Exception as exc:
        logger.exception('Telegram send failed: %s', exc)
        return False


@csrf_exempt
@require_POST
def contact_submit(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'ok': False, 'error': 'Invalid request'}, status=400)

    required = ['first_name', 'last_name', 'email', 'message']
    for field in required:
        if not str(data.get(field, '')).strip():
            return JsonResponse({'ok': False, 'error': f'{field} is required'}, status=400)

    sub = ContactSubmission.objects.create(
        first_name = data.get('first_name', '').strip(),
        last_name  = data.get('last_name',  '').strip(),
        email      = data.get('email',      '').strip(),
        phone      = data.get('phone',      '').strip(),
        company    = data.get('company',    '').strip(),
        service    = data.get('service',    '').strip(),
        budget     = data.get('budget',     '').strip(),
        message    = data.get('message',    '').strip(),
        ip_address = request.META.get('REMOTE_ADDR'),
    )

    sent = _send_telegram(sub)
    if sent != sub.telegram_sent:
        sub.telegram_sent = sent
        sub.save(update_fields=['telegram_sent'])

    return JsonResponse({'ok': True})
