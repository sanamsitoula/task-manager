import os
from flask import Flask
from flask_cors import CORS
from .config import Config
from .models import db

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL',
        'postgresql://taskuser:taskpass@localhost:5432/taskdb'
    )

    if test_config:
        app.config.update(test_config)

    CORS(app)
    db.init_app(app)

    from .routes import api
    app.register_blueprint(api, url_prefix='/')

    with app.app_context():
        db.create_all()

    return app
