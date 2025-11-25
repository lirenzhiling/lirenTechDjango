from django import template
import re
register=template.Library()

@register.filter
def my_filter(value,num):
    reg=re.compile("[0-9\u4e00-\u9fa5，。：“”]+",re.S)
    # reg=re.compile()
    text_list=reg.findall(value)
    ret=','.join(text_list)
    return ret[:num]