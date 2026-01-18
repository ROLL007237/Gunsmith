from conftest import application
from models.models import User, db, select

def test_user(application):
	with application.app_context():
		u = User(username="test", password="<PASSWORD>")
		db.session.add(u)
		db.session.commit()

	with application.app_context():
		query = select(User).where(User.username == "test")
		user = db.session.execute(query).scalar()
		assert user
		assert user.username == "test"

