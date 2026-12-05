from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constant import (
    API_ADD_LINK_MISSING_FIELDS_MESSAG,
    API_ADD_LINK_REQUIRED_URL_MESSAGE,
    API_GET_LINK_NOT_FOUND_MESSAGE,
)
from yacut.error_handlers import InvalidAPIUsage
from yacut.models import URLMap


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_link(short_id):
    urlmap = URLMap.get_by_short(short_id)
    if urlmap is None:
        raise InvalidAPIUsage(
            API_GET_LINK_NOT_FOUND_MESSAGE, HTTPStatus.NOT_FOUND
        )
    return jsonify({'url': urlmap.original}), HTTPStatus.OK


@app.route('/api/id/', methods=['POST'])
def create_link():
    data = request.get_json(silent=True)

    if data is None:
        raise InvalidAPIUsage(
            API_ADD_LINK_MISSING_FIELDS_MESSAG, HTTPStatus.BAD_REQUEST
        )
    if 'url' not in data:
        raise InvalidAPIUsage(
            API_ADD_LINK_REQUIRED_URL_MESSAGE, HTTPStatus.BAD_REQUEST
        )

    urlmap = URLMap.create(data.get('url'), data.get('custom_id'))

    return jsonify(urlmap.to_dict()), HTTPStatus.CREATED
