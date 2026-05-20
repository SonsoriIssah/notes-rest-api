import pytest
from django.contrib.auth.models import User
from notes.models import Note


@pytest.mark.django_db
def test_create_note():
    user = User.objects.create_user(
        username='testuser',
        password='testpass123'
    )

    note = Note.objects.create(
        title='Test Note',
        content='Test Content',
        user=user
    )

    assert note.title == 'Test Note'
    assert note.content == 'Test Content'
    assert note.user == user

from rest_framework.test import APIClient


@pytest.mark.django_db
def test_create_note_endpoint():
    client = APIClient()

    user = User.objects.create_user(
        username='testuser2',
        password='testpass123'
    )

    # Get JWT token
    response = client.post('/api/token/', {
        'username': 'testuser2',
        'password': 'testpass123'
    }, format='json')

    token = response.data['access']

    # Use token to create a note
    client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)

    response = client.post('/notes/', {
        'title': 'Endpoint Test Note',
        'content': 'Created via API'
    }, format='json')

    assert response.status_code == 201