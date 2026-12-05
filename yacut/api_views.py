from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constant import (
    API_ADD_LINK_MISSING_FIELDS_MESSAG,
    API_ADD_LINK_REQUIRED_URL_MESSAGE,
    API_GET_LINK_NOT_FOUND_MESSAGE,
    API_INTERNAL_SERVER_ERROR_MESSAGE,
)
from yacut.error_handlers import InvalidAPIUsage
from yacut.models import URLMap

from .exceptions import ShortIDGenerationError, URLMapError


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

    try:
        urlmap = URLMap.create(data.get('url'), data.get('custom_id'))
    except ShortIDGenerationError as error:
        raise InvalidAPIUsage(str(error), HTTPStatus.SERVICE_UNAVAILABLE)
    except URLMapError as error:
        raise InvalidAPIUsage(str(error), HTTPStatus.BAD_REQUEST)
    except Exception:
        raise InvalidAPIUsage(
            API_INTERNAL_SERVER_ERROR_MESSAGE,
            HTTPStatus.INTERNAL_SERVER_ERROR
        )

    return jsonify(urlmap.to_dict()), HTTPStatus.CREATED
