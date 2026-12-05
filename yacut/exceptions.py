class URLMapError(Exception):
    """Базовое исключение модели URLMap."""


class ShortIDGenerationError(URLMapError):
    """Ошибка генерации короткого идентификатора."""


class ShortIDAlreadyExistsError(URLMapError):
    """Короткий идентификатор уже существует."""


class InvalidShortIDError(URLMapError):
    """Некорректный короткий идентификатор."""
