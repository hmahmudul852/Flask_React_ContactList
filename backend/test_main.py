import unittest
from main import app, db
from models import Contact

class ContactTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_contact(self):
        response = self.app.post('/create_contact', json={
            'firstName': 'John',
            'lastName': 'Doe',
            'email': 'john@example.com'
        })
        self.assertEqual(response.status_code, 201)
        self.assertIn('User created!', response.get_data(as_text=True))

    def test_get_contacts(self):
        self.app.post('/create_contact', json={
            'firstName': 'Jane',
            'lastName': 'Smith',
            'email': 'jane@example.com'
        })
        response = self.app.get('/contacts')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Jane', response.get_data(as_text=True))

    def test_update_contact(self):
        self.app.post('/create_contact', json={
            'firstName': 'Alice',
            'lastName': 'Brown',
            'email': 'alice@example.com'
        })
        with app.app_context():
            contact = Contact.query.filter_by(email='alice@example.com').first()
            contact_id = contact.id
        response = self.app.patch(f'/update_contact/{contact_id}', json={
            'firstName': 'Alicia'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('Usr updated.', response.get_data(as_text=True))

    def test_delete_contact(self):
        self.app.post('/create_contact', json={
            'firstName': 'Bob',
            'lastName': 'White',
            'email': 'bob@example.com'
        })
        with app.app_context():
            contact = Contact.query.filter_by(email='bob@example.com').first()
            contact_id = contact.id
        response = self.app.delete(f'/delete_contact/{contact_id}')
        self.assertEqual(response.status_code, 200)
        self.assertIn('User deleted!', response.get_data(as_text=True))

    def test_create_contact_missing_fields(self):
        response = self.app.post('/create_contact', json={
            'firstName': '',
            'lastName': '',
            'email': ''
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn('You must include a first name, last name and email', response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()
