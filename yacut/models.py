import re
from datetime import datetime, timezone
from http import HTTPStatus

from flask import url_for

from yacut import db
from yacut.constant import (
    API_ADD_LINK_ALREADY_EXISTS_MESSAGE,
    API_INVALID_SHORT_ID_MESSAGE,
    API_SHORT_ID_PATTERN,
    MODEL_MAX_SHORT_ID_ATTEMPTS,
    MODEL_SHORT_ID_GENERATION_ERROR_MESSAGE,
    MODEL_URLMAP_ORIGINAL_MAX_LENGTH,
    MODEL_URLMAP_SHORT_MAX_LENGTH,
)
from yacut.error_handlers import InvalidAPIUsage
from yacut.utils import generate_short_id


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(MODEL_URLMAP_ORIGINAL_MAX_LENGTH))
    short = db.Column(
        db.String(MODEL_URLMAP_SHORT_MAX_LENGTH),
        unique=True,
        nullable=False
    )
    timestamp = db.Column(
        db.DateTime, index=True, default=lambda: datetime.now(timezone.utc)
    )

    def get_by_short(short_id):
        return URLMap.query.filter_by(short=short_id).first()

    @staticmethod
    def get_unique_short_id():
        for _ in range(MODEL_MAX_SHORT_ID_ATTEMPTS):
            short = generate_short_id()

            if not URLMap.get_by_short(short):
                return short

        raise InvalidAPIUsage(
            MODEL_SHORT_ID_GENERATION_ERROR_MESSAGE,
            HTTPStatus.SERVICE_UNAVAILABLE
        )

    @staticmethod
    def create(original, short=None):
        if short and URLMap.get_by_short(short) is not None:
            raise InvalidAPIUsage(
                API_ADD_LINK_ALREADY_EXISTS_MESSAGE,
                HTTPStatus.BAD_REQUEST
            )

        if short and not re.fullmatch(API_SHORT_ID_PATTERN, short):
            raise InvalidAPIUsage(
                API_INVALID_SHORT_ID_MESSAGE,
                HTTPStatus.BAD_REQUEST
            )

        if not short:
            short = URLMap.get_unique_short_id()

        urlmap = URLMap(
            original=original,
            short=short
        )

        db.session.add(urlmap)
        db.session.commit()

        return urlmap

    def get_short_url(self):
        return url_for(
            'redirect_view',
            short=self.short,
            _external=True
        )

    def to_dict(self):
        return dict(
            url=self.original,
            short_link=self.get_short_url()
        )

    def from_dict(self, data):
        for field in ['original', 'short']:
            setattr(self, field, data[field])
