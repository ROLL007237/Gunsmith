from conftest import client, application
from flask import url_for
from models.models import User, db, select

def test_main_page(client):
	response = client.get('/')
	assert response.status_code == 200


def test_signup_page(application, client):
	response = client.get('/user/signup')
	assert response.status_code == 200


