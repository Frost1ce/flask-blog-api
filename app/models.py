#Contains SQLALCHEMY Models

from app import db

class User(db.Model):

    __tablename__="users"

    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    role=db.Column(db.String(50),nullable=False)