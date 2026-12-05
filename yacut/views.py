from flask import flash, redirect, render_template

from yacut import app, db
from yacut.exceptions import URLMapError
from yacut.forms import FilesForm, OriginalForm
from yacut.models import URLMap
from yacut.yandexdisk import async_upload_files_to_yandexdisk


@app.route('/')
def index_view():
    form = OriginalForm()
    return render_template('index.html', form=form)


@app.route('/', methods=['POST'])
def add_link():
    form = OriginalForm()

    if form.validate_on_submit():
        data = form.data

        try:
            urlmap = URLMap.create(data.get(
                'original_link'), data.get('custom_id')
            )
        except URLMapError as error:
            flash(str(error))
        else:
            return render_template(
                'index.html', form=form, short=urlmap.get_short_url()
            )

    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
async def add_image():
    form = FilesForm()

    if form.validate_on_submit():
        urls = await async_upload_files_to_yandexdisk(form.files.data)

        files = []

        for file, url in zip(form.files.data, urls):
            try:
                urlmap = URLMap.create(original=url)
            except URLMapError as error:
                flash(str(error))
                continue

            files.append({
                'name': file.filename,
                'url': urlmap.get_short_url()
            })

        return render_template('upload.html', form=form, urls=files)

    return render_template('upload.html', form=form)


@app.route('/<string:short>')
def redirect_view(short):
    urlmap = URLMap.query.filter_by(short=short).first_or_404()
    return redirect(urlmap.original)
