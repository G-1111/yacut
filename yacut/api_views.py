import re

from flask import jsonify, request

from yacut import app, db
from yacut.constant import (
    API_ADD_LINK_ALREADY_EXISTS_MESSAGE,
    API_ADD_LINK_MISSING_FIELDS_MESSAG,
    API_ADD_LINK_REQUIRED_URL_MESSAGE,
    API_GET_LINK_NOT_FOUND_MESSAGE,
    API_INVALID_SHORT_ID_MESSAGE,
)
from yacut.error_handlers import InvalidAPIUsage
from yacut.models import URLMap
from yacut.utils import get_unique_short_id


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_link(short_id):
    urlmap = URLMap.query.filter_by(short=short_id).first()
    if urlmap is None:
        raise InvalidAPIUsage(API_GET_LINK_NOT_FOUND_MESSAGE, 404)
    return jsonify({'url': urlmap.original}), 200


@app.route('/api/id/', methods=['POST'])
def create_link():
    data = request.get_json(silent=True)
    if data is None:
        raise InvalidAPIUsage(API_ADD_LINK_MISSING_FIELDS_MESSAG, 400)
    if 'url' not in data:
        raise InvalidAPIUsage(API_ADD_LINK_REQUIRED_URL_MESSAGE, 400)
    if URLMap.query.filter_by(short=data.get('custom_id')).first() is not None:
        raise InvalidAPIUsage(API_ADD_LINK_ALREADY_EXISTS_MESSAGE, 400)

    short = data.get('custom_id')

    if short and not re.fullmatch(r'[a-zA-Z0-9]{1,16}', short):
        raise InvalidAPIUsage(API_INVALID_SHORT_ID_MESSAGE, 400)

    if not short:
        short = get_unique_short_id()

    urlmap = URLMap(
        original=data.get('url'),
        short=short
    )
    urlmap.from_dict(data)
    db.session.add(urlmap)
    db.session.commit()
    return jsonify(urlmap.to_dict()), 201
