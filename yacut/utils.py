from random import choices
from string import ascii_letters, digits

from yacut.constant import UTILS_AUTO_SHORT_LENGTH


def generate_short_id():
    """Генерирует случайный короткий идентификатор."""

    result = choices(ascii_letters + digits, k=UTILS_AUTO_SHORT_LENGTH)
    return (''.join(result))
