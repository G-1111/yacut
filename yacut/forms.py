import re

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, MultipleFileField
from wtforms import StringField, ValidationError
from wtforms.validators import DataRequired, Length, Optional

from yacut.constant import (
    ALLOWED_EXTENSIONS,
    API_SHORT_ID_PATTERN,
    FORM_CUSTOM__INVALID_SHORT_ID_MESSAGE,
    FORM_CUSTOM_MAX_LENGTH,
    FORM_CUSTOM_MIN_LENGTH,
    FORM_CUSTOM_SHORT_EXISTS_MESSAGE,
    FORM_CUSTOM_SHORT_LABEL,
    FORM_CUSTOM_SHORT_LENGTH_MESSAGE,
    FORM_FILES_FIELD,
    FORM_FILES_MESSAGE,
    FORM_ORIGINAL_LABEL,
    FORM_ORIGINAL_MAX_LENGTH,
    FORM_ORIGINAL_MIN_LENGTH,
    FORM_ORIGINAL_REQUIRED_MESSAGE,
)
from yacut.models import URLMap


class OriginalForm(FlaskForm):
    original_link = StringField(
        FORM_ORIGINAL_LABEL,
        validators=[DataRequired(message=FORM_ORIGINAL_REQUIRED_MESSAGE),
                    Length(FORM_ORIGINAL_MIN_LENGTH, FORM_ORIGINAL_MAX_LENGTH)]
    )
    custom_id = StringField(
        FORM_CUSTOM_SHORT_LABEL,
        validators=[
            Optional(),
            Length(
                min=FORM_CUSTOM_MIN_LENGTH,
                max=FORM_CUSTOM_MAX_LENGTH,
                message=FORM_CUSTOM_SHORT_LENGTH_MESSAGE
            ),
        ]
    )

    def validate_custom_id(self, field):
        if field.data in FORM_FILES_FIELD or (
            field.data and URLMap.query.filter_by(short=field.data).first()
        ):
            raise ValidationError(FORM_CUSTOM_SHORT_EXISTS_MESSAGE)

        if not re.fullmatch(API_SHORT_ID_PATTERN, field.data):
            raise ValidationError(FORM_CUSTOM__INVALID_SHORT_ID_MESSAGE)


class FilesForm(FlaskForm):
    files = MultipleFileField(
        validators=[
            DataRequired(message=FORM_ORIGINAL_REQUIRED_MESSAGE),
            FileAllowed(ALLOWED_EXTENSIONS, message=(FORM_FILES_MESSAGE))
        ]
    )
