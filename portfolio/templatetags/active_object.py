from django import template

register = template.Library()

@register.simple_tag
def active(obj1, obj2):
    try:
        if obj1.pk == obj2.pk:
            return 'active'
        else:
            return ''
    except:
        return ''
