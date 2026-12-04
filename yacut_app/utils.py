from random import choices
from string import ascii_letters, digits

from yacut_app.constant import UTILS_AUTO_SHORT_LENGTH
from yacut_app.models import URLMap


def generate_short_id():
    """Генерирует случайный короткий идентификатор."""

    result = choices(ascii_letters + digits, k=UTILS_AUTO_SHORT_LENGTH)
    return (''.join(result))


def get_unique_short_id(generate=generate_short_id):
    short = generate()

    while URLMap.query.filter_by(short=short).first():
        short = generate()

    return short