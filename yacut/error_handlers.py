from http import HTTPStatus

from flask import jsonify, render_template

from yacut import app, db


@app.errorhandler(400)
def bad_request(error):
    return render_template('errors/400.html'), HTTPStatus.BAD_REQUEST


@app.errorhandler(403)
def forbidden(error):
    return render_template('errors/403.html'), HTTPStatus.FORBIDDEN


@app.errorhandler(404)
def page_not_found(error):
    return render_template('errors/404.html'), HTTPStatus.NOT_FOUND


@app.errorhandler(405)
def method_not_allowed(error):
    return render_template('errors/405.html'), HTTPStatus.METHOD_NOT_ALLOWED


@app.errorhandler(500)
def internal_server_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), HTTPStatus.INTERNAL_SERVER_ERROR


class InvalidAPIUsage(Exception):
    status_code = HTTPStatus.BAD_REQUEST

    def __init__(self, message, status_code=None):
        super().__init__()
        self.message = message
        if status_code is not None:
            self.status_code = status_code

    def to_dict(self):
        return dict(message=self.message)


@app.errorhandler(InvalidAPIUsage)
def invalid_api_usage(error):
    return jsonify(error.to_dict()), error.status_code
