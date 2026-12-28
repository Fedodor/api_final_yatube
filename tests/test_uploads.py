from http import HTTPStatus

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

from posts.models import Post


@pytest.mark.django_db
def test_post_requires_valid_image(user_client, settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path
    response = user_client.post(
        '/api/v1/posts/',
        {
            'text': 'A post with an invalid image',
            'image': SimpleUploadedFile('photo.png', b'not an image', 'image/png'),
        },
        format='multipart',
    )
    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert 'image' in response.data
    assert not Post.objects.exists()
