from database import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(80), nullable=False)

    # Relacionamento com a outra tabela
    contacts = db.relationship("Contact", backref="user", lazy=True)


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(80), unique=True)
    telephone = db.Column(db.String(80), nullable=False, unique=True)
    favorite = db.Column(db.Boolean, default=False)

    # Coluna que vai guardar a chave primária da outra tabela
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "telephone": self.telephone,
            "favorite": self.favorite
        }