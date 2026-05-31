CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT DEFAULT '',
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO tasks (title, description) VALUES
    ('Learn Docker', 'Understand containers, images, and Dockerfile'),
    ('Learn PostgreSQL', 'Practice SQL queries and database design'),
    ('Build CI/CD pipeline', 'Set up Jenkins with automated testing')
ON CONFLICT DO NOTHING;
