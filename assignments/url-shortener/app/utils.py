import random
import string
import re

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

def is_valid_url(url):
    regex = re.compile(
        r'^(http|https)://'
        r'[\w.-]+'
        r'(\.[a-zA-Z]{2,})'
        r'(/[^\s]*)?$',
        re.IGNORECASE
    )
    return re.match(regex, url) is not None
