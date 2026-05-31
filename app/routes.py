from flask import Blueprint, request, jsonify, render_template
from .models import db, Task

api = Blueprint('api', __name__)


@api.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@api.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'Task Manager API is running'})


@api.route('/docs', methods=['GET'])
def swagger_ui():
    return render_template('swagger.html')


@api.route('/api/openapi.json', methods=['GET'])
def openapi_spec():
    return jsonify({
        "openapi": "3.0.3",
        "info": {
            "title": "Task Manager API",
            "version": "1.0.0",
            "description": "CRUD API for managing tasks"
        },
        "servers": [{"url": "/"}],
        "paths": {
            "/api/health": {
                "get": {
                    "summary": "Health check",
                    "responses": {"200": {"description": "OK"}}
                }
            },
            "/tasks": {
                "get": {
                    "summary": "List all tasks",
                    "responses": {
                        "200": {
                            "description": "Array of tasks",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "array",
                                        "items": {"$ref": "#/components/schemas/Task"}
                                    }
                                }
                            }
                        }
                    }
                },
                "post": {
                    "summary": "Create a task",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {"$ref": "#/components/schemas/TaskInput"}
                            }
                        }
                    },
                    "responses": {
                        "201": {"description": "Created", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Task"}}}},
                        "400": {"description": "Title is required"}
                    }
                }
            },
            "/tasks/{task_id}": {
                "get": {
                    "summary": "Get a task by ID",
                    "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                    "responses": {
                        "200": {"description": "Task object", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Task"}}}},
                        "404": {"description": "Not found"}
                    }
                },
                "put": {
                    "summary": "Update a task",
                    "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                    "requestBody": {
                        "required": True,
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/TaskInput"}}}
                    },
                    "responses": {
                        "200": {"description": "Updated task"},
                        "404": {"description": "Not found"}
                    }
                },
                "delete": {
                    "summary": "Delete a task",
                    "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                    "responses": {
                        "200": {"description": "Deleted"},
                        "404": {"description": "Not found"}
                    }
                }
            }
        },
        "components": {
            "schemas": {
                "Task": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "title": {"type": "string"},
                        "description": {"type": "string"},
                        "completed": {"type": "boolean"},
                        "created_at": {"type": "string", "format": "date-time"}
                    }
                },
                "TaskInput": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "description": {"type": "string"},
                        "completed": {"type": "boolean"}
                    },
                    "required": ["title"]
                }
            }
        }
    })


@api.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return jsonify([t.to_dict() for t in tasks])

@api.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task.to_dict())

@api.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    task = Task(
        title=data['title'],
        description=data.get('description', ''),
        completed=data.get('completed', False)
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

@api.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    data = request.get_json()
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'completed' in data:
        task.completed = data['completed']
    db.session.commit()
    return jsonify(task.to_dict())

@api.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    db.session.delete(task)
    db.session.commit()
    return jsonify({'message': 'Task deleted'}), 200
