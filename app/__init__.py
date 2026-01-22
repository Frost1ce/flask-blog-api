#Initializes Flask app & registers blueprints

from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db=SQLAlchemy()

def create_app():
    app=Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///data.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
    app.config["SECRET_KEY"]="your-secret-key" #Replace with a Strong secret

    db.init_app(app)

    from app.models import User

    with app.app_context():
        db.create_all()

        if not User.query.first():
            db.session.add_all([
                User(name="Alice",role="admin"),
                User(name="Bob", role="user"),
                User(name="Charlie", role="user"),
                User(name="David", role="moderator"),
                User(name="Eve", role="user"),
            ])
            db.session.commit()

    from app.routes.users import user_bp
    from app.routes.auth import auth_bp

    app.register_blueprint(user_bp,url_prefix="/users")
    app.register_blueprint(auth_bp,url_prefix="/auth")

    return app