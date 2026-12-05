API_GET_LINK_NOT_FOUND_MESSAGE = 'Указанный id не найден'
API_ADD_LINK_MISSING_FIELDS_MESSAG = 'Отсутствует тело запроса'
API_ADD_LINK_ALREADY_EXISTS_MESSAGE = (
    'Предложенный вариант короткой ссылки уже существует.'
)
API_ADD_LINK_REQUIRED_URL_MESSAGE = '"url" является обязательным полем!'
API_INVALID_SHORT_ID_MESSAGE = 'Указано недопустимое имя для короткой ссылки'
API_SHORT_ID_PATTERN = r'[a-zA-Z0-9]{1,16}'
API_INTERNAL_SERVER_ERROR_MESSAGE = 'Внутренняя ошибка сервера.'

MODEL_URLMAP_ORIGINAL_MAX_LENGTH = 6
MODEL_URLMAP_SHORT_MAX_LENGTH = 64
MODEL_MAX_SHORT_ID_ATTEMPTS = 1000
MODEL_SHORT_ID_GENERATION_ERROR_MESSAGE = (
    'Не удалось создать уникальную короткую ссылку. '
    'Пожалуйста, попробуйте позже.'
)

FORM_ORIGINAL_LABEL = 'Введите оригинальную ссылку'
FORM_ORIGINAL_REQUIRED_MESSAGE = 'Обязательное поле'
FORM_ORIGINAL_MIN_LENGTH = 1
FORM_ORIGINAL_MAX_LENGTH = 256
FORM_CUSTOM_MAX_LENGTH = 16
FORM_CUSTOM_MIN_LENGTH = 1
FORM_CUSTOM_SHORT_LABEL = 'Введите свой вариант сокращённой ссылки'
FORM_CUSTOM_SHORT_LENGTH_MESSAGE = (
    'Длина короткой ссылки не должна превышать 16 символов'
)
FORM_CUSTOM_SHORT_EXISTS_MESSAGE = (
    'Предложенный вариант короткой ссылки уже существует.'
)
FORM_CUSTOM__INVALID_SHORT_ID_MESSAGE = (
    'Указано недопустимое имя для короткой ссылки'
)
FORM_FILES_FIELD = ('files',)
ALLOWED_EXTENSIONS = ('jpg', 'jpeg', 'png',)
FORM_FILES_MESSAGE = (
    f'Выберите файлы с расширением {", ".join(ALLOWED_EXTENSIONS)}'
)

UTILS_AUTO_SHORT_LENGTH = 6
