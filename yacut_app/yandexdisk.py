import asyncio
import os

import aiohttp
from dotenv import load_dotenv

load_dotenv()

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'

REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'

DISK_TOKEN = os.environ.get('DISK_TOKEN')

AUTH_HEADERS = {
    'Authorization': f'OAuth {DISK_TOKEN}'
}


async def async_upload_files_to_yandexdisk(images):
    if images is not None:

        tasks = []

        async with aiohttp.ClientSession() as session:
            for image in images:
                tasks.append(
                    asyncio.ensure_future(
                        upload_file_and_get_url(session, image)
                    )
                )
            urls = await asyncio.gather(*tasks)
        return urls


async def upload_file_and_get_url(session, image):
    path = f'app: /{image.filename}'

    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=AUTH_HEADERS,
        params={'path': path, 'overwrite': 'true'}
    ) as response:
        response.raise_for_status()
        data = await response.json()
        upload_url = data['href']

    async with session.put(
        upload_url,
        data=image.read()
    ) as response:
        response.raise_for_status()

    async with session.get(
        DOWNLOAD_LINK_URL,
        headers=AUTH_HEADERS,
        params={'path': path}
    ) as response:
        response.raise_for_status()
        data = await response.json()
        url = data['href']
        print('YANDEX STATUS:', response.status)
    return url
