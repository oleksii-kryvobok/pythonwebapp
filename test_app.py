import unittest
from app import app, db, User, Task

class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def test_home_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_register_user(self):
        response = self.app.post('/register', data=dict(
            username='testuser',
            password='password123'
        ), follow_redirects=True)

        self.assertEqual(response.status_code, 200)

        with app.app_context():
            user = User.query.filter_by(username='testuser').first()
            self.assertIsNotNone(user)

    def test_task_creation_requires_login(self):
        response = self.app.post('/tasks', data=dict(title='New Task'), follow_redirects=True)
        self.assertIn(b'alert-danger', response.data) 

if __name__ == '__main__':
    unittest.main()