import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'postgresql://taskuser:taskpass@localhost:5432/taskdb'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
