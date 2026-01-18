import pytest
from application import create_app
from models.models import db


@pytest.fixture()
def application():
	app, socketio = create_app(
		database='sqlite:///:memory:',
		testing=True
	)
	with app.app_context():
		# create db for the test (in memory)
		db.create_all()

		yield app  # for tmp database usage

		# clean-up
		db.session.remove()
		db.drop_all()

	return app  # for app instance purposes (e.g. db)


@pytest.fixture()
def client(application):
	return application.test_client(use_cookies=False)
