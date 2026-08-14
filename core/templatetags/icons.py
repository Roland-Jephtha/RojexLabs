from django import template
from django.templatetags.static import static
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag
def icon(name, css_class='icon'):
    href = static('icons/sprite.svg') + f'#icon-{name}'
    return mark_safe(f'<svg class="{css_class}" aria-hidden="true"><use href="{href}"></use></svg>')


@register.filter
def split(value, sep=','):
    return [v.strip() for v in value.split(sep)]
