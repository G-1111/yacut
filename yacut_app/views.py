from flask import redirect, render_template, request

from yacut_app.forms import FilesForm, OriginalForm
from yacut_app.models import URLMap
from yacut_app.utils import get_unique_short_id
from yacut_app.yandexdisk import async_upload_files_to_yandexdisk

from . import app, db


@app.route('/')
def index_view():
    form = OriginalForm()
    return render_template('index.html', form=form)


@app.route('/', methods=['POST'])
def add_link():
    form = OriginalForm()

    if form.validate_on_submit():
        data = form.data

        if not data.get('custom_id'):
            short = get_unique_short_id()
            data['custom_id'] = short

        urlmap = URLMap(
            original=data['original_link'],
            short=data['custom_id']
        )

        db.session.add(urlmap)
        db.session.commit()

        return render_template(
            'index.html', form=form, short=urlmap.short)

    return render_template('index.html', form=form)


@app.route('/upload', methods=['GET', 'POST'])
async def add_image():
    form = FilesForm()

    if form.validate_on_submit():
        urls = await async_upload_files_to_yandexdisk(form.files.data)

        files = []

        for file, url in zip(form.files.data, urls):
            short = get_unique_short_id()

            urlmap = URLMap(original=url, short=short)
            db.session.add(urlmap)

            files.append({
                'name': file.filename,
                'url': request.url_root + short
            })

        db.session.commit()

        return render_template('upload.html', form=form, urls=files)

    return render_template('upload.html', form=form)


@app.route('/<string:short>')
def redirect_view(short):
    urlmap = URLMap.query.filter_by(short=short).first_or_404()
    return redirect(urlmap.original)
