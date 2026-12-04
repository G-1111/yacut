from datetime import datetime, timezone

from flask import request

from yacut_app import db
from yacut_app.constant import (
    MODEL_URLMAP_ORIGINAL_MAX_LENGTH,
    MODEL_URLMAP_SHORT_MAX_LENGTH,
)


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

    def to_dict(self):
        print(request.url_root + self.short)
        return dict(
            url=self.original,
            short_link=request.url_root + self.short
        )

    def from_dict(self, data):
        for field in ['original', 'short']:
            if field in data:
                setattr(self, field, data[field])
