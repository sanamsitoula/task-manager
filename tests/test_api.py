import os
import pytest
from app import create_app
from app.models import db

@pytest.fixture
def app():
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    application = create_app(test_config={'TESTING': True})

    with application.app_context():
        db.create_all()
        yield application
        db.drop_all()
        db.engine.dispose()

    del os.environ['DATABASE_URL']

@pytest.fixture
def client(app):
    return app.test_client()

def test_create_task(client):
    resp = client.post('/tasks', json={'title': 'Test task'})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data['title'] == 'Test task'
    assert data['completed'] is False

def test_create_task_missing_title(client):
    resp = client.post('/tasks', json={})
    assert resp.status_code == 400

def test_get_tasks(client):
    client.post('/tasks', json={'title': 'Task 1'})
    client.post('/tasks', json={'title': 'Task 2'})
    resp = client.get('/tasks')
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) == 2

def test_get_single_task(client):
    resp = client.post('/tasks', json={'title': 'My task'})
    task_id = resp.get_json()['id']
    resp = client.get(f'/tasks/{task_id}')
    assert resp.status_code == 200
    assert resp.get_json()['title'] == 'My task'

def test_get_nonexistent_task(client):
    resp = client.get('/tasks/999')
    assert resp.status_code == 404

def test_update_task(client):
    resp = client.post('/tasks', json={'title': 'Old title'})
    task_id = resp.get_json()['id']
    resp = client.put(f'/tasks/{task_id}', json={'title': 'New title', 'completed': True})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['title'] == 'New title'
    assert data['completed'] is True

def test_delete_task(client):
    resp = client.post('/tasks', json={'title': 'Delete me'})
    task_id = resp.get_json()['id']
    resp = client.delete(f'/tasks/{task_id}')
    assert resp.status_code == 200
    resp = client.get(f'/tasks/{task_id}')
    assert resp.status_code == 404
