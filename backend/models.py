from config import db  # Import database instance from config


class Contact(db.Model):  # Define Contact model
    id = db.Column(db.Integer, primary_key=True)  # Unique ID for each contact
    first_name = db.Column(db.String(80), unique=False, nullable=False)  # First name
    last_name = db.Column(db.String(80), unique=False, nullable=False)  # Last name
    email = db.Column(db.String(120), unique=True, nullable=False)  # Email address (unique)

    def to_json(self):  # Convert model instance to JSON
        return {
            "id": self.id,
            "firstName": self.first_name,
            "lastName": self.last_name,
            "email": self.email,
        }
